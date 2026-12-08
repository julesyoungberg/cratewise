# Graph Report - music-cluster  (2026-12-08)

## Corpus Check
- 198 files · ~168,779 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 6)

## Summary
- 3698 nodes · 8562 edges · 160 communities (125 shown, 35 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 676 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7cd46022`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Database
- ensure_collection
- samples.py
- Config
- .upsert_track
- media.py
- fit_collection
- FeatureExtractor
- numpy
- build_layout
- api.py
- ClusterEngine
- vector_with
- cratewise/pretrained.py
- run_discovery
- serato.py
- metrics.py
- with
- metadata.py
- run_cli
- with
- .get_collection
- test_api.py
- get_db
- steps
- test_sample_profile.py
- .upsert_track
- library/+page.svelte
- run
- argument
- vocabulary
- SvelteKit app shell (app.html)
- groups/+page.svelte
- pathlib
- pypi
- test_api_workflow.py
- sort/[id]/+page.svelte
- test_eval.py
- get_context
- EmbeddingSpace
- GroupSorter
- test_profiles.py
- organizer.py
- command
- Waveform.svelte
- groups/[id]/+page.svelte
- analysis.py
- make_vector
- tag
- find_audio_files
- discover/+page.svelte
- pytest
- file_group
- test_eval.py
- post
- cli.py
- Command-line reference
- beat_scores
- export_collection
- tag_tracks
- EVALUATION.md
- report.py
- TestImportAndFit
- library.py
- discover/[id]/+page.svelte
- suggest_names
- capture.ts
- main.rs
- promote_candidate
- display_name
- test_tag_storage.py
- .fit
- devDependencies
- TestDataDir
- download.py
- test_tagging.py
- TestSortSession
- INSTALL.md
- Sorting music with cratewise
- analyze_files
- new_music
- api.ts
- test_library.py
- organizer.py
- make_icons.py
- compilerOptions
- _require_collection
- Tutorial: sort your first batch of new music
- config.py
- scripts
- CLAUDE.md project instructions
- build_site.py
- utils.ts
- re
- expand_seeds
- _Unpickler
- cratewise apply
- steps
- with
- shutil
- analyze_paths
- package.json
- ui/package.json
- eslint.config.js
- ApiError
- settings/+page.svelte
- TestTracks
- TrackTags
- fixtures.py
- json
- inputs
- render
- e2e/conftest.py
- TestOneBigUnsortedPile
- app.ts
- with
- .prettierrc.json
- _parse
- describe_all
- music-cluster README
- build.yml
- eval.yml
- get_track_audio
- ExportConflict
- @sveltejs/vite-plugin-svelte
- fake_extraction
- is_available
- RhythmProfile
- tempo_band
- FakeAudio
- prune_missing
- parse_extensions
- cratewise discover
- @sveltejs/kit
- tailwindcss
- build
- on
- steps
- add_sidecar_to_appimage.sh
- TestAudioAndWaveform
- datasets.py
- setup.ts
- plan
- release
- env
- on
- embedding
- evaluate
- suites
- +layout.ts
- install-graphify.sh
- music-cluster

## God Nodes (most connected - your core abstractions)
1. `Database` - 156 edges
2. `Config` - 109 edges
3. `run_cli()` - 54 edges
4. `EmbeddingSpace` - 50 edges
5. `Command-line reference` - 46 edges
6. `analyze_files()` - 43 edges
7. `notifyError()` - 42 edges
8. `build_layout()` - 40 edges
9. `run_discovery()` - 39 edges
10. `get_context()` - 37 edges

## Surprising Connections (you probably didn't know these)
- `LLM naming setting` --semantically_similar_to--> `Optional LLM naming for discovery`  [INFERRED] [semantically similar]
  docs/tutorial.md → README.md
- `Overlap report (per-group accuracy, confusion matrix)` --semantically_similar_to--> `Self-check (leave-one-out re-sort)`  [INFERRED] [semantically similar]
  docs/tutorial.md → README.md
- `Settings screen` --semantically_similar_to--> `Configuration (config.yaml, per-profile overrides)`  [INFERRED] [semantically similar]
  docs/tutorial.md → README.md
- `Files stay put until you say so (dry run, undo, four filing modes)` --semantically_similar_to--> `Dry run and undo for every filing mode`  [INFERRED] [semantically similar]
  site/index.html → CLAUDE.md
- `Two promises (you define the groups; nothing on disk changes until you say so)` --semantically_similar_to--> `User-defined groups principle`  [INFERRED] [semantically similar]
  docs/tutorial.md → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **First sort loop: import, fit, check, sort, review, apply** — docs_cli_groups_import_tree, docs_cli_fit, docs_cli_check, docs_cli_sort, docs_cli_review, docs_cli_apply [EXTRACTED 1.00]
- **Sorting suites sharing the simulated-library protocol** — evaluation_sorting_fma, evaluation_sorting_fma_sub, evaluation_sorting_folders, evaluation_simulated_libraries [EXTRACTED 1.00]
- **Sorting pipeline: features, tuned space, fair distance, confident decision, learning** — readme_feature_vector, readme_lda_pca_space, readme_centroid_knn_distance, readme_confidence_margin, readme_unmatched, readme_learn_on_commit [EXTRACTED 1.00]
- **Beat and tempo improvement loop via GiantSteps evals** — _claude_daily_work_offbeat_four_on_floor_fix, _claude_daily_work_tempo_four_thirds_error, _claude_daily_work_beat_misses, evaluation_tempo_giantsteps, eval_baselines_datasets [INFERRED 0.85]
- **File-writing commands with preview, confirmation and undo** — docs_cli_apply, docs_cli_undo, docs_cli_groups_file, docs_cli_groups_serato, docs_tutorial_commit_dialog [INFERRED 0.85]
- **File safety guarantees: confirm, dry run, undo** — claude_user_confirmation_rule, claude_dry_run_and_undo, site_index_files_safety_section, claude_default_library_protection [INFERRED 0.85]

## Communities (160 total, 35 thin omitted)

### Community 0 - "Database"
Cohesion: 0.04
Nodes (11): Database, _stack(), _tag_clauses(), reject_candidate(), embed_tracks(), normalize(), test_an_undo_log_from_before_backups_gains_the_column(), test_legacy_database_is_migrated() (+3 more)

### Community 1 - "ensure_collection"
Cohesion: 0.06
Nodes (22): worker(), add_tracks_to_group(), create_group(), ensure_collection(), file_url_to_path(), find_collection(), import_folder_as_group(), import_folders_as_groups() (+14 more)

### Community 2 - "samples.py"
Cohesion: 0.05
Nodes (36): get_track_sample_profile(), _audio_evidence(), audio_scores(), Category, classify(), classify_many(), classify_vector(), describe_for_display() (+28 more)

### Community 3 - "Config"
Cohesion: 0.10
Nodes (9): update_config(), _coerce(), config_cmd(), init(), Config, TestDefaults, TestPaths, TestSetAndSave (+1 more)

### Community 4 - ".upsert_track"
Cohesion: 0.10
Nodes (17): add_track(), test_deleting_a_collection_cascades(), test_feature_matrix_drops_mismatched_dimensions(), test_feature_matrix_reports_only_what_it_found(), test_features_round_trip_exactly(), test_group_names_are_unique_per_collection(), test_model_round_trip(), test_reanalysis_keeps_the_track_id_and_its_memberships() (+9 more)

### Community 5 - "media.py"
Cohesion: 0.06
Nodes (20): cached_waveform(), clear_waveform_memory_cache(), compute_waveform(), extract_artwork(), media_type_for(), parse_range_header(), _remember(), _resize_envelope() (+12 more)

### Community 6 - "fit_collection"
Cohesion: 0.04
Nodes (34): utc_now(), _with_json(), load_group_features(), accept_all_confident(), commit_session(), create_session(), decide(), _default_session_name() (+26 more)

### Community 7 - "FeatureExtractor"
Cohesion: 0.06
Nodes (17): analyze_one(), _chroma_peak_count(), FeatureExtractor, _first_time_at_or_above(), _first_time_at_or_below(), _harmonic_support(), _onset_count(), _percussive_ratio() (+9 more)

### Community 8 - "numpy"
Cohesion: 0.08
Nodes (25): _align(), _analyze(), _band_onsets(), _busy_sixteenths(), _choose_downbeat(), _consistency(), _double(), _fold() (+17 more)

### Community 9 - "build_layout"
Cohesion: 0.07
Nodes (20): build_layout(), describe_sample_vector(), describe_vector(), euclidean_distance(), family_weight_vector(), FeatureLayout, _frame_blocks(), layout_for_dim() (+12 more)

### Community 10 - "api.py"
Cohesion: 0.10
Nodes (12): browse(), BulkDecisionRequest, CollectionUpdate, decide_item(), decide_items(), DecisionRequest, get_feature_set(), get_task() (+4 more)

### Community 11 - "ClusterEngine"
Cohesion: 0.08
Nodes (8): ClusterEngine, select_exemplars(), blobs(), TestCluster, TestConstruction, TestEstimateK, TestGranularity, TestSelectExemplars

### Community 12 - "vector_with"
Cohesion: 0.08
Nodes (15): _build_candidates(), audio_descriptors(), bpm_range_label(), dominant_genre(), group_stats(), _representative_bpm(), _sample_layout(), suggest_label() (+7 more)

### Community 13 - "cratewise/pretrained.py"
Cohesion: 0.07
Nodes (25): cache_path(), embed(), decode(), check(), _device(), embed_files(), load_model(), _loaded() (+17 more)

### Community 14 - "run_discovery"
Cohesion: 0.12
Nodes (6): _apply_llm_names(), _default_run_name(), run_discovery(), collect_files(), TestRunDiscovery, TestCollectFiles

### Community 15 - "serato.py"
Cohesion: 0.09
Nodes (29): build_crate(), check_serato_dir(), _crate_name(), _crate_path(), _edited(), _fingerprint(), read_crate(), _read_manifest() (+21 more)

### Community 16 - "metrics.py"
Cohesion: 0.07
Nodes (28): accuracy(), auroc(), balanced_accuracy(), brier(), confusion_pairs(), expected_calibration_error(), macro_f1(), per_class() (+20 more)

### Community 17 - "with"
Cohesion: 0.05
Nodes (41): concurrency, cancel-in-progress, group, run, os, python-version, jobs, python (+33 more)

### Community 18 - "metadata.py"
Cohesion: 0.08
Nodes (11): _first_value(), _from_filename(), _parse_bpm(), _parse_year(), read_metadata(), FakeTags, TestFirstValue, TestFromFilename (+3 more)

### Community 19 - "run_cli"
Cohesion: 0.10
Nodes (5): run_cli(), TestCollections, TestFoldersIAlreadyHave, TestInit, TestLibraryCommands

### Community 20 - "with"
Cohesion: 0.06
Nodes (39): concurrency, cancel-in-progress, group, run, env, NODE_VERSION, PYTHON_VERSION, jobs (+31 more)

### Community 21 - ".get_collection"
Cohesion: 0.12
Nodes (9): fit_collection(), load_sorter(), sorter_config_for(), track_vectors(), test_fit_reports_separable_groups(), TestFitting, TestPretrainedFeatureSet, test_a_collections_profile_cannot_be_changed_by_update() (+1 more)

### Community 22 - "test_api.py"
Cohesion: 0.06
Nodes (13): client(), _tags(), test_a_group_colour_persists_without_marking_the_fit_stale(), test_audio_can_be_revalidated_rather_than_refetched(), test_dry_run_commit_writes_nothing(), test_fit_and_check(), test_saving_the_group_form_with_only_new_notes_keeps_the_fit(), test_tagging_runs_as_a_task() (+5 more)

### Community 23 - "get_db"
Cohesion: 0.11
Nodes (24): check_collection(), _compact_tags(), delete_collection(), delete_discovery_run(), delete_group(), delete_session(), get_candidate_members(), get_config() (+16 more)

### Community 24 - "steps"
Cohesion: 0.06
Nodes (36): name, runs-on, steps, name, runs-on, steps, concurrency, cancel-in-progress (+28 more)

### Community 25 - "test_sample_profile.py"
Cohesion: 0.08
Nodes (18): bass(), build_pack(), chord(), described(), extractor(), hat(), kick(), pack() (+10 more)

### Community 26 - ".upsert_track"
Cohesion: 0.07
Nodes (27): config(), db(), make_centres(), no_torch(), missing(), populated(), rng(), temp_dir() (+19 more)

### Community 27 - "library/+page.svelte"
Cohesion: 0.07
Nodes (31): pollTask(), analyze(), analyzeOpen, analyzePath, analyzeProfile, assignOpen, beatFilter, collection (+23 more)

### Community 28 - "run"
Cohesion: 0.14
Nodes (9): _probe(), _progress(), run(), _sorting(), _store(), _with_embedding(), find_tempo_column(), NotEnoughData (+1 more)

### Community 29 - "argument"
Cohesion: 0.10
Nodes (15): apply(), candidates_cmd(), collection_delete(), echo_error(), echo_plan(), eval_download(), groups_file(), run() (+7 more)

### Community 32 - "groups/+page.svelte"
Cohesion: 0.07
Nodes (32): load(), start(), accuracyByGroup, collection, error, EXPORT_FORMATS, exportFormat, exporting (+24 more)

### Community 33 - "pathlib"
Cohesion: 0.17
Nodes (6): main(), main(), main(), fail(), main(), python_executable()

### Community 34 - "pypi"
Cohesion: 0.06
Nodes (32): name, runs-on, steps, concurrency, cancel-in-progress, group, jobs, build (+24 more)

### Community 35 - "test_api_workflow.py"
Cohesion: 0.06
Nodes (10): client(), collection(), finish(), fitted(), TestConfig, TestDiscovery, TestFileGroup, TestInfo (+2 more)

### Community 36 - "sort/[id]/+page.svelte"
Cohesion: 0.07
Nodes (28): filtered, {
    groups,
    onSelect,
    selectedId = null
  }, query, Group, acceptedCount, commitOpen, committing, current (+20 more)

### Community 37 - "test_eval.py"
Cohesion: 0.09
Nodes (25): Item, key_accuracy(), key_score(), parse_key(), tempo_accuracy(), beat_cases(), _beat_label_accuracy(), _beat_misses() (+17 more)

### Community 38 - "get_context"
Cohesion: 0.08
Nodes (26): analyze(), worker(), AnalyzeRequest, create_discovery_run(), worker(), create_session(), worker(), DiscoverRequest (+18 more)

### Community 39 - "EmbeddingSpace"
Cohesion: 0.11
Nodes (8): EmbeddingSpace, labelled(), TestDescribe, TestFeatureWeights, TestFit, TestSupervision, TestTransform, TestEmbedding

### Community 40 - "GroupSorter"
Cohesion: 0.09
Nodes (4): GroupProfile, GroupSorter, Suggestion, test_fit_requires_two_usable_groups()

### Community 41 - "test_profiles.py"
Cohesion: 0.11
Nodes (9): names(), TestExtractorConfig, test_config_layers_profile_defaults_over_the_global_section(), test_every_span_belongs_to_a_family(), test_extractor_config_carries_the_profile(), test_known_profiles(), test_layout_is_recovered_from_a_vector_width(), test_sample_sorting_weights_the_envelope() (+1 more)

### Community 42 - "organizer.py"
Cohesion: 0.11
Nodes (25): CommitPlan, CommitResult, execute_plan(), plan_commit(), undo_session(), make_file(), test_a_backup_that_fails_leaves_the_file_where_it_was(), test_a_copy_that_fails_partway_leaves_the_replaced_file_in_place() (+17 more)

### Community 43 - "command"
Cohesion: 0.09
Nodes (21): analyze(), check(), collection_create(), collection_list(), discover(), fit(), get_context(), groups_add() (+13 more)

### Community 44 - "Waveform.svelte"
Cohesion: 0.07
Nodes (46): progress, scrub(), attempt, bars, canvas, container, data, draw() (+38 more)

### Community 45 - "groups/[id]/+page.svelte"
Cohesion: 0.09
Nodes (27): { group, size = 'sm' }, CRATE_COLOR_NAMES, CRATE_COLORS, crateColor(), CrateColorName, crateColorName(), isCrateColor(), deleteOpen (+19 more)

### Community 46 - "analysis.py"
Cohesion: 0.12
Nodes (10): analyze(), cache_path(), _code_fingerprint(), default_config(), _essentia_reference(), _signature(), _stamp(), resolve_worker_count() (+2 more)

### Community 47 - "make_vector"
Cohesion: 0.13
Nodes (15): SorterConfig, make_vector(), build_sorter(), test_a_moderately_distant_cluster_is_unmatched(), test_a_small_group_survives_beside_a_large_one(), test_distant_track_is_unmatched(), test_evaluate_flags_confusable_pairs(), test_evaluate_reports_perfect_separation() (+7 more)

### Community 48 - "tag"
Cohesion: 0.13
Nodes (22): tag(), bar(), descriptors(), groove(), test_a_four_to_the_floor_at_95_is_not_house(), test_a_key_is_only_reported_when_there_is_one(), test_a_sparse_bar_at_drum_and_bass_tempo_is_not_a_four_to_the_floor(), test_a_steady_kick_at_124_is_danceable_and_a_pad_is_not() (+14 more)

### Community 49 - "find_audio_files"
Cohesion: 0.12
Nodes (8): compute_file_checksum(), find_audio_files(), format_duration(), TestChecksum, TestFindAudioFiles, TestFormatDuration, TestGetFileInfo, touch()

### Community 50 - "discover/+page.svelte"
Cohesion: 0.04
Nodes (54): @fontsource/ibm-plex-mono, lucide-svelte, dependencies, @fontsource/ibm-plex-mono@^5.3.0, lucide-svelte@^0.469.0, {
    icon,
    title,
    description = '',
    children
  }, {
    title = 'Something went wrong',
    message = '',
    onRetry = undefined
  }, { message = 'Loading...', compact = false } (+46 more)

### Community 51 - "pytest"
Cohesion: 0.16
Nodes (14): analyze(), tag_audio(), test_duration_survives_the_round_trip(), test_a_broken_kick_keeps_its_tempo(), test_a_dotted_eighth_riff_does_not_speed_up_the_tempo(), test_a_pad_is_beatless(), test_a_slow_backbeat_is_not_doubled(), test_half_speed_tempo_readings_are_doubled() (+6 more)

### Community 52 - "file_group"
Cohesion: 0.15
Nodes (3): file_group(), _is_inside(), TestFileGroup

### Community 53 - "test_eval.py"
Cohesion: 0.24
Nodes (12): simulate(), SimulationSettings, _library(), test_a_failed_embedding_keeps_the_hand_feature_result(), test_an_embedding_is_scored_alone_and_with_the_features(), test_constant_confidence_baselines_report_no_calibration(), test_only_missing_data_is_a_skip(), broken() (+4 more)

### Community 54 - "post"
Cohesion: 0.08
Nodes (20): accept_confident(), add_group_members(), AddMembersRequest, CollectionRequest, commit_session(), CommitRequest, ConfigUpdate, create_collection() (+12 more)

### Community 55 - "cli.py"
Cohesion: 0.11
Nodes (10): collection(), eval_group(), format_confidence(), groups(), review(), review_session(), samples_group(), sort() (+2 more)

### Community 56 - "Command-line reference"
Cohesion: 0.07
Nodes (32): cratewise collection create, cratewise collection delete, cratewise collection list, Command-line reference, cratewise eval compare, cratewise eval download, cratewise eval run, cratewise groups add (+24 more)

### Community 57 - "beat_scores"
Cohesion: 0.09
Nodes (21): _beat_rules(), beat_scores(), danceability_score(), describe_audio(), drum_presence(), energy_score(), estimate_key(), genre_scores() (+13 more)

### Community 58 - "export_collection"
Cohesion: 0.06
Nodes (32): _absolute(), build_rekordbox_xml(), build_traktor_nml(), collect_playlists(), export_collection(), _is_our_export(), _is_windows_path(), _kind() (+24 more)

### Community 59 - "tag_tracks"
Cohesion: 0.25
Nodes (3): tag_tracks(), TaggingResult, test_tracks_analysed_before_tagging_can_be_tagged_later()

### Community 60 - "EVALUATION.md"
Cohesion: 0.10
Nodes (28): Daily project work log, Dataset evals in GitHub Actions (cache limits), beat_misses report table (PR #33), Minor-loop key misread (relative major), Offbeat-grid four-to-the-floor fix (PR #34), 4/3 tempo error fix (PR #35, SLOWER_CONSISTENCY_FLOOR), Release process (version tag, draft release), Dataset eval baseline (datasets.md) (+20 more)

### Community 61 - "report.py"
Cohesion: 0.19
Nodes (13): eval_compare(), eval_run(), build(), compare(), _fmt(), _git_commit(), _jsonable(), load() (+5 more)

### Community 62 - "TestImportAndFit"
Cohesion: 0.09
Nodes (4): genre_folder(), TestBrowse, TestErrors, TestImportAndFit

### Community 63 - "library.py"
Cohesion: 0.06
Nodes (10): cosine_similarity(), _family_of_span(), _tag_one(), job(), prompt_for(), get(), is_sample(), Profile (+2 more)

### Community 64 - "discover/[id]/+page.svelte"
Cohesion: 0.07
Nodes (47): dismiss(), Notification, NotificationKind, notifications, notify(), notifyError(), notifyInfo(), notifySuccess() (+39 more)

### Community 65 - "suggest_names"
Cohesion: 0.11
Nodes (8): _render(), _render_samples(), suggest_names(), enabled_config(), FakeMessages, install_fake_anthropic(), TestRender, TestSuggestNames

### Community 66 - "capture.ts"
Cohesion: 0.06
Nodes (41): @playwright/test, pile, repoRoot, uiDir, exportDir, repoRoot, crate, repoRoot (+33 more)

### Community 67 - "main.rs"
Cohesion: 0.13
Nodes (8): api_base(), ApiBase, ApiProcess, free_port(), main(), shutdown(), SIDECAR, start_api()

### Community 69 - "display_name"
Cohesion: 0.13
Nodes (8): _energy_bounds(), _pattern_row(), search(), _tag_line(), tags_find(), tags_show(), display_name(), TestDisplayName

### Community 70 - "test_tag_storage.py"
Cohesion: 0.16
Nodes (9): test_analysis_tags_music_as_it_goes(), payload(), tagged(), test_a_mood_filter_matches_whole_words_only(), test_counts_break_down_the_library(), test_deleting_a_track_deletes_its_tags(), test_saving_again_replaces(), test_tags_round_trip() (+1 more)

### Community 72 - "devDependencies"
Cohesion: 0.11
Nodes (18): autoprefixer, concurrently, eslint, postcss, prettier, svelte-check, @testing-library/svelte, @types/node (+10 more)

### Community 74 - "download.py"
Cohesion: 0.21
Nodes (7): download_fma(), download_giantsteps(), _fetch(), _md5(), _remote_size(), _unzip(), test_a_corrupt_preview_is_downloaded_again()

### Community 75 - "test_tagging.py"
Cohesion: 0.12
Nodes (12): genre_from_tag(), best_beat(), test_a_busy_snare_band_is_not_a_dembow_answer(), test_a_dembow_over_a_shaker_is_still_a_dembow(), test_a_four_to_the_floor_tracked_at_double_tempo_stays_one(), test_a_kick_on_every_beat_is_four_to_the_floor_outside_its_usual_tempos(), test_a_late_four_on_the_floor_with_a_busy_snare_band_is_not_a_break(), test_beat_type_survives_a_wrong_downbeat() (+4 more)

### Community 77 - "INSTALL.md"
Cohesion: 0.11
Nodes (15): FORMATS.md supported audio formats, Default scan extensions, librosa + FFmpeg decoding, Mixed format libraries, Prebuilt desktop installers (unsigned), MUSIC_CLUSTER_DB / MUSIC_CLUSTER_CONFIG overrides, Upgrading from 1.x (clustering-era migration), Frozen API Tauri sidecar (+7 more)

### Community 78 - "Sorting music with cratewise"
Cohesion: 0.14
Nodes (13): 1. Set up groups (once), 2. Sort the new music (no files change), 3. Review the uncertain tracks, 4. Show the plan, 5. Apply, only after a yes, 6. Undo, Install, Other filing commands (+5 more)

### Community 79 - "analyze_files"
Cohesion: 0.14
Nodes (5): analyze_files(), finish(), TestAnalyzeFiles, TestEmbedOnAnalyze, missing()

### Community 81 - "api.ts"
Cohesion: 0.07
Nodes (38): Icon, label, { profile = 'music', size = 'md' }, resolved, beat, energyTone, { tags, compact = false }, del() (+30 more)

### Community 82 - "test_library.py"
Cohesion: 0.17
Nodes (4): AnalysisResult, audio_tree(), fake_extraction(), TestAnalysisResult

### Community 83 - "organizer.py"
Cohesion: 0.09
Nodes (12): _back_up(), _backup_folder(), _perform(), PlannedAction, _restore_backup(), _take_back(), _unique_path(), write_playlist() (+4 more)

### Community 84 - "make_icons.py"
Cohesion: 0.21
Nodes (6): icns_bytes(), ico_bytes(), main(), png_bytes(), render(), sample()

### Community 85 - "compilerOptions"
Cohesion: 0.14
Nodes (13): compilerOptions, allowJs, checkJs, esModuleInterop, forceConsistentCasingInFileNames, lib, moduleResolution, resolveJsonModule (+5 more)

### Community 86 - "_require_collection"
Cohesion: 0.17
Nodes (9): create_group(), export_groups(), get_collection(), GroupRequest, list_groups(), _model_payload(), promote_candidate(), PromoteRequest (+1 more)

### Community 87 - "Tutorial: sort your first batch of new music"
Cohesion: 0.14
Nodes (20): cratewise analyze, cratewise config, cratewise fit, cratewise groups import-tree, cratewise review, cratewise sessions, cratewise sort, Sort session (open / committed) (+12 more)

### Community 88 - "config.py"
Cohesion: 0.20
Nodes (3): data_dir(), env(), TestSection

### Community 89 - "scripts"
Cohesion: 0.14
Nodes (14): scripts, build, check, check:watch, dev, format, format:check, lint (+6 more)

### Community 90 - "CLAUDE.md project instructions"
Cohesion: 0.09
Nodes (20): Claude graphify skill pointer (.claude/CLAUDE.md), graphify skill (/graphify), CLAUDE.md project instructions, graphify knowledge graph rules, Ponytail: simplest solution that works, Testing layers (unit, closed loop, UI unit, browser, screenshots), Writing rules (plain language, no em-dashes, one name per thing), Publishing guide (+12 more)

### Community 91 - "build_site.py"
Cohesion: 0.26
Nodes (5): build(), load_values(), main(), placeholders(), render()

### Community 92 - "utils.ts"
Cohesion: 0.11
Nodes (26): clsx, tailwind-merge, clsx@^2.0.0, tailwind-merge@^2.2.0, { confidence, label = '' }, tone, boxes, icons (+18 more)

### Community 93 - "re"
Cohesion: 0.24
Nodes (6): _site(), test_missing_screenshot_fails(), test_real_site_builds_with_every_local_reference_present(), test_refuses_to_replace_a_folder_it_did_not_make(), test_unknown_key_fails(), test_values_are_escaped_and_placeholders_reported()

### Community 96 - "cratewise apply"
Cohesion: 0.16
Nodes (12): cratewise apply, CLI conventions (--collection, --profile, --workers, recursion), cratewise groups file, cratewise undo, Commit dialog dry run, Overwrite backups for undo, Collection profile (music vs sample), 96-dimension feature vector (125 for samples) (+4 more)

### Community 97 - "steps"
Cohesion: 0.21
Nodes (12): steps, GH_TOKEN, steps, steps, env, id, if, name (+4 more)

### Community 98 - "with"
Cohesion: 0.17
Nodes (12): with, cache, cache-dependency-path, if-no-files-found, key, merge-multiple, name, node-version (+4 more)

### Community 99 - "shutil"
Cohesion: 0.27
Nodes (4): build(), main(), smoke_test(), write_test_tone()

### Community 101 - "package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^1.6.3, name, private, scripts, tauri, tauri:build (+3 more)

### Community 102 - "ui/package.json"
Cohesion: 0.11
Nodes (18): @fontsource/ibm-plex-sans, @fontsource/ibm-plex-sans-condensed, jsdom, prettier-plugin-svelte, svelte-eslint-parser, typescript, @vitest/coverage-v8, @fontsource/ibm-plex-sans@^5.3.0 (+10 more)

### Community 103 - "eslint.config.js"
Cohesion: 0.18
Nodes (10): eslint-config-prettier, @eslint/js, eslint-plugin-svelte, globals, typescript-eslint, eslint-config-prettier@^9.1.2, @eslint/js@^9.39.5, eslint-plugin-svelte@^2.46.1 (+2 more)

### Community 104 - "ApiError"
Cohesion: 0.09
Nodes (24): vitest, vitest@^2.1.9, audioCount, current, directories, error, loading, parent (+16 more)

### Community 105 - "settings/+page.svelte"
Cohesion: 0.13
Nodes (19): applyTheme(), DEFAULT_THEME, isDark(), parseTheme(), storedTheme(), Theme, THEME_KEY, config (+11 more)

### Community 107 - "TrackTags"
Cohesion: 0.27
Nodes (3): label_for(), TrackTags, test_energy_level_spans_one_to_ten()

### Community 108 - "fixtures.py"
Cohesion: 0.27
Nodes (4): main(), build_library(), tag(), write_track()

### Community 109 - "json"
Cohesion: 0.12
Nodes (7): cli(), main(), test_a_suite_without_its_data_is_skipped_not_fatal(), test_eval_run_writes_a_report_and_compares_against_a_baseline(), _commands(), test_every_command_and_option_is_in_the_cli_doc(), test_progress_bar_starts_a_new_bar_for_a_second_pass()

### Community 110 - "inputs"
Cohesion: 0.20
Nodes (10): limit, trials, default, description, required, workflow_dispatch, default, description (+2 more)

### Community 111 - "render"
Cohesion: 0.36
Nodes (4): _hat(), _kick(), render(), _snare()

### Community 112 - "e2e/conftest.py"
Cohesion: 0.31
Nodes (4): cli_runner(), library_root(), music(), workspace()

### Community 113 - "TestOneBigUnsortedPile"
Cohesion: 0.12
Nodes (3): imported(), TestConfigCommand, TestOneBigUnsortedPile

### Community 114 - "app.ts"
Cohesion: 0.18
Nodes (16): svelte, onChange(), activeCollection, activeCollectionId, collections, collectionsLoaded, groups, loadCollections() (+8 more)

### Community 115 - "with"
Cohesion: 0.22
Nodes (9): with, cache, cache-dependency-path, if-no-files-found, key, name, path, python-version (+1 more)

### Community 116 - ".prettierrc.json"
Cohesion: 0.22
Nodes (8): overrides, plugins, printWidth, semi, singleQuote, tabWidth, trailingComma, useTabs

### Community 118 - "describe_all"
Cohesion: 0.33
Nodes (3): get_info(), list_profiles(), describe_all()

### Community 119 - "music-cluster README"
Cohesion: 0.20
Nodes (11): cratewise check, Overlap report (per-group accuracy, confusion matrix), cratewise command-line tool, Desktop app (review screen with previews and waveforms), Existing folders workflow (import-tree, fit, check, sort, apply), Installation (installers, FFmpeg, source), music-cluster README, Performance characteristics (+3 more)

### Community 120 - "build.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 121 - "eval.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, jobs, name, permissions, contents

### Community 124 - "@sveltejs/vite-plugin-svelte"
Cohesion: 0.25
Nodes (5): @sveltejs/adapter-static, @sveltejs/vite-plugin-svelte, @sveltejs/adapter-static@^3.0.0, @sveltejs/vite-plugin-svelte@^4.0.0, config

### Community 132 - "cratewise discover"
Cohesion: 0.24
Nodes (11): Candidate group, cratewise candidates, cratewise discover, Environment variables (MUSIC_CLUSTER_DB, MUSIC_CLUSTER_CONFIG, ANTHROPIC_API_KEY), cratewise samples classify, Discover screen (methods, candidates, keep as group), LLM naming setting, Samples walkthrough (+3 more)

### Community 133 - "@sveltejs/kit"
Cohesion: 0.40
Nodes (4): @sveltejs/kit, vite, @sveltejs/kit@^2.0.0, vite@^5.0.0

### Community 135 - "build"
Cohesion: 0.29
Nodes (7): name, needs, runs-on, strategy, build, fail-fast, matrix

### Community 136 - "on"
Cohesion: 0.29
Nodes (7): on, pull_request, push, workflow_dispatch, paths, branches, tags

### Community 137 - "steps"
Cohesion: 0.29
Nodes (7): steps, id, if, name, run, timeout-minutes, uses

### Community 145 - "datasets.py"
Cohesion: 0.14
Nodes (13): data_dir(), fma(), folder_tree(), _giantsteps(), giantsteps_key(), giantsteps_tempo(), _read_fma_genres(), _read_fma_tracks() (+5 more)

### Community 148 - "plan"
Cohesion: 0.40
Nodes (5): plan, matrix, name, outputs, runs-on

### Community 149 - "release"
Cohesion: 0.40
Nodes (5): release, if, name, needs, runs-on

### Community 150 - "env"
Cohesion: 0.40
Nodes (5): EMBEDDING, LIMIT, REQUESTED, TRIALS, env

### Community 151 - "on"
Cohesion: 0.40
Nodes (5): on, pull_request, schedule, paths, cron

### Community 156 - "embedding"
Cohesion: 0.50
Nodes (4): default, description, required, embedding

### Community 157 - "evaluate"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, evaluate

### Community 158 - "suites"
Cohesion: 0.50
Nodes (4): suites, default, description, required

### Community 160 - "+layout.ts"
Cohesion: 0.50
Nodes (3): prerender, ssr, trailingSlash

## Knowledge Gaps
- **44 isolated node(s):** `music-cluster`, `PATH`, `cratewise command-line tool`, `Desktop app (review screen with previews and waveforms)`, `Installation (installers, FFmpeg, source)` (+39 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1411 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Database` connect `Database` to `ensure_collection`, `prune_missing`, `Config`, `.upsert_track`, `fit_collection`, `api.py`, `vector_with`, `run_discovery`, `serato.py`, `run_cli`, `.get_collection`, `test_api.py`, `get_db`, `.upsert_track`, `argument`, `get_context`, `organizer.py`, `command`, `file_group`, `cli.py`, `export_collection`, `tag_tracks`, `library.py`, `promote_candidate`, `test_tag_storage.py`, `analyze_files`, `organizer.py`, `_require_collection`, `expand_seeds`, `analyze_paths`, `fixtures.py`, `TestOneBigUnsortedPile`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 46 inferred relationships involving `Database` (e.g. with `_require_collection()` and `resolve_collection_or_exit()`) actually correct?**
  _`Database` has 46 INFERRED edges - model-reasoned connections that need verification._
- **What connects `music-cluster`, `PATH`, `cratewise command-line tool` to the rest of the system?**
  _44 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Database` be split into smaller, more focused modules?**
  _Cohesion score 0.043697094486387554 - nodes in this community are weakly interconnected._
- **Why does `Config` connect `Config` to `ensure_collection`, `fit_collection`, `api.py`, `run_discovery`, `run_cli`, `.get_collection`, `test_api.py`, `get_db`, `.upsert_track`, `pathlib`, `get_context`, `test_profiles.py`, `command`, `analysis.py`, `file_group`, `cli.py`, `tag_tracks`, `library.py`, `suggest_names`, `promote_candidate`, `TestDataDir`, `analyze_files`, `config.py`, `expand_seeds`, `analyze_paths`, `fixtures.py`, `TestOneBigUnsortedPile`, `is_available`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `Config` (e.g. with `review_session()` and `_apply_llm_names()`) actually correct?**
  _`Config` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `ensure_collection` be split into smaller, more focused modules?**
  _Cohesion score 0.05921325051759834 - nodes in this community are weakly interconnected._