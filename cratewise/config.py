"""Configuration management for Cratewise."""

import copy
import os
from typing import Any, Dict, Optional

import yaml

from . import profiles


DATA_DIR = "~/.cratewise"
# Where libraries made before the rename to Cratewise live. It stays in use until
# ~/.cratewise holds a config or database, so the database, its backups and undo
# history keep working; nothing is moved or deleted. An empty ~/.cratewise does not
# count, so a stray or half-done mkdir can't hide the old library.
OLD_DATA_DIR = "~/.music-cluster"


def data_dir() -> str:
    """The folder for the database, config and playlists, as a ``~`` path."""
    new = os.path.expanduser(DATA_DIR)
    in_use = any(os.path.exists(os.path.join(new, name)) for name in ("config.yaml", "library.db"))
    if not in_use and os.path.isdir(os.path.expanduser(OLD_DATA_DIR)):
        return OLD_DATA_DIR
    return DATA_DIR


def env(name: str) -> Optional[str]:
    """``CRATEWISE_<name>``, or the ``MUSIC_CLUSTER_<name>`` it replaced."""
    return os.environ.get(f"CRATEWISE_{name}") or os.environ.get(f"MUSIC_CLUSTER_{name}")


DEFAULT_CONFIG: Dict[str, Any] = {
    "database": {
        "path": None,  # <data folder>/library.db, set per Config
    },
    "feature_extraction": {
        "sample_rate": 44100,
        "frame_size": 2048,
        "hop_size": 1024,
        "mfcc_coefficients": 20,
        "analysis_version": "2.0.0",
        # Analysing the middle of a track is both faster and more representative
        # than intros/outros. 0 disables excerpting.
        "excerpt_seconds": 90,
    },
    "sorting": {
        # How the reference space is built before distances are measured.
        # auto | none | pca | lda | nca
        "projection": "auto",
        "pca_variance": 0.95,
        "max_components": 40,
        # Share of the space devoted to what separates the existing groups.
        "discriminant_weight": 0.7,
        # Distance to a group blends its k nearest references with its centroid.
        "neighbors": 5,
        # Measured on simulated libraries (EVALUATION.md): leaning on the
        # centroid beats leaning on the nearest few references, which are noisy.
        "knn_weight": 0.3,
        # "hand" or "ast": AST sorts FMA genres at 0.646 top-1 vs 0.447 for the
        # hand features, and the owner's DJ crates at 0.486 vs 0.389
        # (EVALUATION.md). Without torch and transformers it falls back to hand.
        "feature_set": "ast",
        # Dividing each group's distance by its own spread was meant to keep a
        # broad folder from swallowing a tight one; measured, it does the
        # opposite and buries small folders (recall 0.10 vs 0.32 without it).
        "scale_normalization": False,
        "temperature": 0.25,
        # Decision thresholds.
        # 0.7 was chosen on the hand features (simulated FMA libraries: 58%
        # precise at 7.7% coverage, 55% at 16% for 0.6). It stays for AST,
        # which files more tracks and more of them correctly at 0.7 (same
        # tracks, hand vs AST: FMA 68% at 5% vs 80% at 34%, one DJ's crates
        # 34% at 2% vs 55% at 4%). EVALUATION.md "Auto-filing on AST".
        "auto_accept_confidence": 0.7,
        "min_margin": 0.08,
        "novelty_factor": 3.0,
        # Relative importance of each feature family.
        "feature_weights": {
            "timbre": 1.0,
            "rhythm": 1.0,
            "harmony": 1.0,
            "dynamics": 1.0,
        },
        # Add accepted tracks to their group as new references on commit.
        "learn_on_commit": True,
    },
    "discovery": {
        "algorithm": "hdbscan",
        "granularity": "normal",
        "min_group_size": 8,
        "max_candidates": 30,
        "exemplars_per_candidate": 5,
        "detection_method": "silhouette",
    },
    "organize": {
        # playlist | copy | move | symlink
        "mode": "playlist",
        "playlist_format": "m3u8",
        "playlist_dir": None,  # <data folder>/playlists, set per Config
        "relative_paths": False,
        "on_conflict": "skip",  # skip | rename | overwrite
        "dry_run_first": True,
    },
    "labeling": {
        # Optional LLM assist for naming discovered groups.
        "llm_enabled": False,
        "llm_model": "claude-sonnet-5",
        "llm_api_key_env": "ANTHROPIC_API_KEY",
    },
    "tagging": {
        # Tag music (genre, beat type, mood, energy, danceability, key) while
        # analysing it. Shares the decode with feature extraction, so it adds
        # measurement time but no second read of the file.
        "on_analyze": True,
    },
    "performance": {
        "batch_size": 100,
        "num_workers": -1,  # -1 = use all CPUs
    },
}


class Config:
    """Layered configuration: defaults overridden by a user YAML file."""

    def __init__(self, config_path: Optional[str] = None):
        # Decided once, so the config, database and playlists never land in different folders.
        self.data_dir = data_dir()
        if config_path is None:
            config_path = env("CONFIG") or os.path.expanduser(f"{self.data_dir}/config.yaml")

        self.config_path = config_path
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        defaults = copy.deepcopy(DEFAULT_CONFIG)
        defaults["database"]["path"] = f"{self.data_dir}/library.db"
        defaults["organize"]["playlist_dir"] = f"{self.data_dir}/playlists"
        if not os.path.exists(self.config_path):
            return defaults
        try:
            with open(self.config_path) as handle:
                user_config = yaml.safe_load(handle) or {}
            return self._merge_configs(defaults, user_config)
        except Exception as exc:
            print(f"Warning: failed to load config from {self.config_path}: {exc}")
            print("Using default configuration.")
            return defaults

    def _merge_configs(self, default: Dict, user: Dict) -> Dict:
        result = dict(default)
        for key, value in user.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_configs(result[key], value)
            else:
                result[key] = value
        return result

    def save(self) -> None:
        directory = os.path.dirname(self.config_path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(self.config_path, "w") as handle:
            yaml.dump(self.config, handle, default_flow_style=False, sort_keys=False)

    def get(self, *keys: str, default: Any = None) -> Any:
        value: Any = self.config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value

    def set(self, keys: list, value: Any) -> None:
        """Set a nested value by key path, creating intermediate dicts."""
        target = self.config
        for key in keys[:-1]:
            if not isinstance(target.get(key), dict):
                target[key] = {}
            target = target[key]
        target[keys[-1]] = value

    def section(self, name: str, profile: Optional[str] = None) -> Dict[str, Any]:
        """A copy of one top-level section, resolved for an audio profile.

        Three layers, each overriding the one before:

        1. the section as configured (defaults plus the user's YAML),
        2. the profile's own defaults, for the handful of settings where
           samples genuinely need different values than tracks,
        3. the user's per-profile overrides under ``<section>.profiles.<name>``,
           which is how a profile default gets argued with.
        """
        resolved = copy.deepcopy(self.get(name, default={}) or {})
        overrides = resolved.pop("profiles", None) or {}

        profile_name = profiles.normalize(profile)
        resolved = self._merge_configs(resolved, profiles.get(profile_name).overrides(name))

        user_overrides = overrides.get(profile_name) if isinstance(overrides, dict) else None
        if isinstance(user_overrides, dict):
            resolved = self._merge_configs(resolved, user_overrides)

        return resolved

    def get_db_path(self) -> str:
        path = env("DB") or self.get("database", "path", default=f"{self.data_dir}/library.db")
        return os.path.expanduser(path)

    def get_cache_dir(self) -> str:
        """Where derived data (waveforms) lives — beside the database by default."""
        path = env("CACHE") or self.get("database", "cache_dir", default=None)
        if not path:
            path = os.path.join(os.path.dirname(self.get_db_path()), "cache")
        return os.path.expanduser(path)

    def extractor_config(self, profile: Optional[str] = None) -> Dict[str, Any]:
        """Keyword arguments for :class:`~cratewise.extractor.FeatureExtractor`."""
        section = self.section("feature_extraction", profile)
        return {
            "sample_rate": section.get("sample_rate", 44100),
            "frame_size": section.get("frame_size", 2048),
            "hop_size": section.get("hop_size", 1024),
            "n_mfcc": section.get("mfcc_coefficients", 20),
            "excerpt_seconds": section.get("excerpt_seconds", 90),
            "max_seconds": section.get("max_seconds"),
            "profile": profiles.normalize(profile),
        }

    @staticmethod
    def create_default_config(config_path: Optional[str] = None) -> "Config":
        config = Config(config_path)
        config.save()
        return config
