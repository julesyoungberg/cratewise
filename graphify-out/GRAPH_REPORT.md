# Graph Report - music-cluster  (2026-12-08)

## Corpus Check
- 197 files · ~167,180 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 6)

## Summary
- 3680 nodes · 8549 edges · 164 communities (131 shown, 33 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 687 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `858e79b1`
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
- read_metadata
- run_cli
- with
- .get_collection
- test_api.py
- get_db
- steps
- test_sample_profile.py
- devDependencies
- library/+page.svelte
- djexport.py
- sorting.py
- tagging.py
- SvelteKit app shell (app.html)
- groups/+page.svelte
- shutil
- pypi
- test_api_workflow.py
- sort/[id]/+page.svelte
- test_eval.py
- get_context
- EmbeddingSpace
- GroupSorter
- organizer.py
- plan_commit
- command
- Waveform.svelte
- groups/[id]/+page.svelte
- analysis.py
- make_vector
- tag
- find_audio_files
- api.ts
- pytest
- file_group
- sorting_sim.py
- post
- cli.py
- Command-line reference
- beat_scores
- export_collection
- track_vectors
- EVALUATION.md
- report.py
- TestImportAndFit
- groups.py
- discover/[id]/+page.svelte
- suggest_names
- capture.ts
- main.rs
- promote_candidate
- tests/conftest.py
- test_tag_storage.py
- .fit
- e2e/conftest.py
- .get_db_path
- display_name
- test_tagging.py
- .section
- INSTALL.md
- download.py
- analyze_files
- new_music
- discover/+page.svelte
- test_library.py
- CommitPlan
- make_icons.py
- compilerOptions
- fixtures.py
- Tutorial: sort your first batch of new music
- TestSortSession
- scripts
- CLAUDE.md project instructions
- _require_collection
- utils.ts
- progress_bar
- expand_seeds
- Suggestion
- cratewise apply
- steps
- with
- build_site.py
- analyze_paths
- package.json
- ui/package.json
- apply
- ApiError
- settings/+page.svelte
- is_available
- TrackTags
- eslint.config.js
- json
- inputs
- render
- tag_tracks
- TestOneBigUnsortedPile
- app.ts
- with
- .prettierrc.json
- _perform
- describe_all
- music-cluster README
- build.yml
- eval.yml
- get_track_audio
- _parse
- @sveltejs/vite-plugin-svelte
- fake_extraction
- add_tracks_to_group
- RhythmProfile
- serato_track_path
- FakeAudio
- prune_missing
- _Groove
- cratewise discover
- config_cmd
- ExportConflict
- build
- on
- steps
- tailwindcss
- add_sidecar_to_appimage.sh
- TestAudioAndWaveform
- format_duration
- datasets.py
- setup.ts
- plan
- release
- env
- on
- @sveltejs/kit
- embedding
- evaluate
- suites
- genre_folder
- +layout.ts
- install-graphify.sh
- music-cluster

## God Nodes (most connected - your core abstractions)
1. `Database` - 156 edges
2. `Config` - 111 edges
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

## Communities (164 total, 33 thin omitted)

### Community 0 - "Database"
Cohesion: 0.05
Nodes (11): Database, _build_candidates(), normalize(), test_analysis_under_one_profile_does_not_satisfy_the_other(), test_analysis_tags_music_as_it_goes(), test_an_undo_log_from_before_backups_gains_the_column(), test_legacy_database_is_migrated(), test_the_database_directory_is_created_on_demand() (+3 more)

### Community 1 - "ensure_collection"
Cohesion: 0.06
Nodes (15): ensure_collection(), file_url_to_path(), find_collection(), import_folder_as_group(), import_folders_as_groups(), looks_like_playlist(), read_playlist(), collect_files() (+7 more)

### Community 2 - "samples.py"
Cohesion: 0.05
Nodes (38): get_track_sample_profile(), describe_sample_vector(), describe_vector(), FeatureLayout, _audio_evidence(), audio_scores(), Category, classify() (+30 more)

### Community 3 - "Config"
Cohesion: 0.14
Nodes (7): update_config(), init(), Config, TestDefaults, TestSection, TestSetAndSave, TestUserOverrides

### Community 4 - ".upsert_track"
Cohesion: 0.06
Nodes (36): create_group(), make_centres(), populated(), seeded(), test_a_sample_track_reports_its_category_and_measurements(), test_info_reports_what_was_analysed_under_each_profile(), test_the_sample_view_of_a_music_only_track_is_a_404(), test_tracks_can_be_filtered_by_profile() (+28 more)

### Community 5 - "media.py"
Cohesion: 0.06
Nodes (20): cached_waveform(), clear_waveform_memory_cache(), compute_waveform(), extract_artwork(), media_type_for(), parse_range_header(), _remember(), _resize_envelope() (+12 more)

### Community 6 - "fit_collection"
Cohesion: 0.07
Nodes (24): fit_collection(), profile_of(), resolve_collection(), accept_all_confident(), create_session(), decide(), score_session(), test_new_one_shots_are_sorted_into_the_right_folders() (+16 more)

### Community 7 - "FeatureExtractor"
Cohesion: 0.07
Nodes (16): _chroma_peak_count(), FeatureExtractor, _first_time_at_or_above(), _first_time_at_or_below(), _harmonic_support(), _onset_count(), _percussive_ratio(), aggregate_features() (+8 more)

### Community 8 - "numpy"
Cohesion: 0.08
Nodes (25): _align(), _analyze(), _band_onsets(), _busy_sixteenths(), _choose_downbeat(), _consistency(), _double(), _fold() (+17 more)

### Community 9 - "build_layout"
Cohesion: 0.06
Nodes (24): build_layout(), cosine_similarity(), euclidean_distance(), _family_of_span(), family_weight_vector(), _frame_blocks(), layout_for_dim(), _solve_n_mfcc() (+16 more)

### Community 10 - "api.py"
Cohesion: 0.08
Nodes (21): add_group_members(), AddMembersRequest, browse(), BulkDecisionRequest, CollectionRequest, CollectionUpdate, commit_session(), CommitRequest (+13 more)

### Community 11 - "ClusterEngine"
Cohesion: 0.08
Nodes (8): ClusterEngine, select_exemplars(), blobs(), TestCluster, TestConstruction, TestEstimateK, TestGranularity, TestSelectExemplars

### Community 12 - "vector_with"
Cohesion: 0.06
Nodes (19): prompt_for(), audio_descriptors(), bpm_range_label(), dominant_genre(), group_stats(), _representative_bpm(), suggest_label(), tempo_band() (+11 more)

### Community 13 - "cratewise/pretrained.py"
Cohesion: 0.08
Nodes (24): cache_path(), embed(), decode(), check(), _device(), embed_files(), load_model(), _loaded() (+16 more)

### Community 14 - "run_discovery"
Cohesion: 0.16
Nodes (4): _apply_llm_names(), _default_run_name(), run_discovery(), TestRunDiscovery

### Community 15 - "serato.py"
Cohesion: 0.10
Nodes (26): build_crate(), check_serato_dir(), _crate_name(), _crate_path(), _edited(), _fingerprint(), read_crate(), _read_manifest() (+18 more)

### Community 16 - "metrics.py"
Cohesion: 0.11
Nodes (14): accuracy(), balanced_accuracy(), brier(), confusion_pairs(), expected_calibration_error(), macro_f1(), parse_key(), reliability() (+6 more)

### Community 17 - "with"
Cohesion: 0.05
Nodes (41): concurrency, cancel-in-progress, group, run, os, python-version, jobs, python (+33 more)

### Community 18 - "read_metadata"
Cohesion: 0.09
Nodes (11): _first_value(), _from_filename(), _parse_bpm(), _parse_year(), read_metadata(), FakeTags, TestFirstValue, TestFromFilename (+3 more)

### Community 19 - "run_cli"
Cohesion: 0.09
Nodes (6): run_cli(), TestCollections, TestConfigCommand, TestFoldersIAlreadyHave, TestInit, TestLibraryCommands

### Community 20 - "with"
Cohesion: 0.06
Nodes (39): concurrency, cancel-in-progress, group, run, env, NODE_VERSION, PYTHON_VERSION, jobs (+31 more)

### Community 21 - ".get_collection"
Cohesion: 0.07
Nodes (13): _tag_clauses(), _with_json(), load_sorter(), sorter_config_for(), test_touch_collection_marks_the_model_stale(), TestFitting, test_a_collections_profile_cannot_be_changed_by_update(), test_a_v2_database_opens_and_keeps_its_vectors() (+5 more)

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

### Community 26 - "devDependencies"
Cohesion: 0.11
Nodes (18): autoprefixer, concurrently, eslint, postcss, prettier, svelte-check, @testing-library/svelte, @types/node (+10 more)

### Community 27 - "library/+page.svelte"
Cohesion: 0.07
Nodes (31): pollTask(), analyze(), analyzeOpen, analyzePath, analyzeProfile, assignOpen, beatFilter, collection (+23 more)

### Community 28 - "djexport.py"
Cohesion: 0.12
Nodes (12): _absolute(), build_rekordbox_xml(), build_traktor_nml(), _is_windows_path(), _kind(), _posix_volume(), rekordbox_location(), _startup_volume_name() (+4 more)

### Community 29 - "sorting.py"
Cohesion: 0.11
Nodes (10): utc_now(), commit_session(), _default_session_name(), _learn_from_commit(), _now(), pending_assignments(), plan_session_commit(), session_overview() (+2 more)

### Community 30 - "tagging.py"
Cohesion: 0.11
Nodes (13): _tag_one(), job(), describe_audio(), estimate_key(), genre_from_tag(), _hits(), _odd_snare_lead(), _pick() (+5 more)

### Community 32 - "groups/+page.svelte"
Cohesion: 0.07
Nodes (32): load(), start(), accuracyByGroup, collection, error, EXPORT_FORMATS, exportFormat, exporting (+24 more)

### Community 33 - "shutil"
Cohesion: 0.12
Nodes (10): main(), build(), main(), smoke_test(), write_test_tone(), main(), main(), fail() (+2 more)

### Community 34 - "pypi"
Cohesion: 0.06
Nodes (32): name, runs-on, steps, concurrency, cancel-in-progress, group, jobs, build (+24 more)

### Community 35 - "test_api_workflow.py"
Cohesion: 0.08
Nodes (6): TestConfig, TestFileGroup, TestInfo, TestPrune, TestSimilar, TestTracks

### Community 36 - "sort/[id]/+page.svelte"
Cohesion: 0.07
Nodes (28): filtered, {
    groups,
    onSelect,
    selectedId = null
  }, query, Group, acceptedCount, commitOpen, committing, current (+20 more)

### Community 37 - "test_eval.py"
Cohesion: 0.07
Nodes (30): Item, key_accuracy(), key_score(), per_class(), tempo_accuracy(), beat_cases(), _beat_label_accuracy(), _beat_misses() (+22 more)

### Community 38 - "get_context"
Cohesion: 0.08
Nodes (27): analyze(), worker(), AnalyzeRequest, create_discovery_run(), worker(), create_session(), worker(), DiscoverRequest (+19 more)

### Community 39 - "EmbeddingSpace"
Cohesion: 0.11
Nodes (8): EmbeddingSpace, labelled(), TestDescribe, TestFeatureWeights, TestFit, TestSupervision, TestTransform, TestEmbedding

### Community 40 - "GroupSorter"
Cohesion: 0.11
Nodes (3): GroupProfile, GroupSorter, _robust_scale()

### Community 41 - "organizer.py"
Cohesion: 0.13
Nodes (8): _back_up(), _backup_folder(), _restore_backup(), _safe_filename(), undo_session(), _unique_path(), ensure_directory(), TestEnsureDirectory

### Community 42 - "plan_commit"
Cohesion: 0.16
Nodes (22): execute_plan(), plan_commit(), make_file(), test_a_backup_that_fails_leaves_the_file_where_it_was(), test_a_copy_that_fails_partway_leaves_the_replaced_file_in_place(), test_a_move_that_fails_after_placing_the_file_puts_both_files_back(), test_conflicts_are_skipped_by_default(), test_copy_leaves_the_original_in_place() (+14 more)

### Community 43 - "command"
Cohesion: 0.09
Nodes (25): analyze(), candidates_cmd(), collection_create(), collection_delete(), collection_list(), discover(), eval_download(), get_context() (+17 more)

### Community 44 - "Waveform.svelte"
Cohesion: 0.07
Nodes (46): progress, scrub(), attempt, bars, canvas, container, data, draw() (+38 more)

### Community 45 - "groups/[id]/+page.svelte"
Cohesion: 0.09
Nodes (27): { group, size = 'sm' }, CRATE_COLOR_NAMES, CRATE_COLORS, crateColor(), CrateColorName, crateColorName(), isCrateColor(), deleteOpen (+19 more)

### Community 46 - "analysis.py"
Cohesion: 0.12
Nodes (10): analyze(), analyze_one(), cache_path(), _code_fingerprint(), default_config(), _essentia_reference(), _signature(), _stamp() (+2 more)

### Community 47 - "make_vector"
Cohesion: 0.13
Nodes (15): SorterConfig, make_vector(), build_sorter(), test_a_moderately_distant_cluster_is_unmatched(), test_a_small_group_survives_beside_a_large_one(), test_distant_track_is_unmatched(), test_evaluate_flags_confusable_pairs(), test_evaluate_reports_perfect_separation() (+7 more)

### Community 48 - "tag"
Cohesion: 0.18
Nodes (13): tag(), descriptors(), test_a_four_to_the_floor_at_95_is_not_house(), test_a_key_is_only_reported_when_there_is_one(), test_a_steady_kick_at_124_is_danceable_and_a_pad_is_not(), test_a_straight_beat_is_not_groovy_and_a_swung_one_is(), test_empty_measurements_give_empty_tags(), test_louder_denser_brighter_is_more_energetic() (+5 more)

### Community 49 - "find_audio_files"
Cohesion: 0.16
Nodes (6): compute_file_checksum(), find_audio_files(), TestChecksum, TestFindAudioFiles, TestGetFileInfo, touch()

### Community 50 - "api.ts"
Cohesion: 0.07
Nodes (38): Icon, label, { profile = 'music', size = 'md' }, resolved, beat, energyTone, { tags, compact = false }, del() (+30 more)

### Community 51 - "pytest"
Cohesion: 0.12
Nodes (19): analyze(), test_a_broken_kick_keeps_its_tempo(), test_a_dotted_eighth_riff_does_not_speed_up_the_tempo(), test_a_pad_is_beatless(), test_a_slow_backbeat_is_not_doubled(), test_half_speed_tempo_readings_are_doubled(), test_rendered_grooves_are_tagged_as_drawn(), test_samples_are_not_tagged() (+11 more)

### Community 52 - "file_group"
Cohesion: 0.15
Nodes (3): file_group(), _is_inside(), TestFileGroup

### Community 53 - "sorting_sim.py"
Cohesion: 0.06
Nodes (33): auroc(), _probe(), _progress(), run(), _sorting(), _store(), _with_embedding(), _baselines() (+25 more)

### Community 54 - "post"
Cohesion: 0.12
Nodes (11): accept_confident(), find_similar(), prune(), reject_candidate(), remove_serato_crates(), run_tagging(), SeedExpandRequest, SeratoRequest (+3 more)

### Community 55 - "cli.py"
Cohesion: 0.11
Nodes (9): collection(), eval_group(), groups(), info(), prune(), samples_group(), tags_group(), tags_summary() (+1 more)

### Community 56 - "Command-line reference"
Cohesion: 0.07
Nodes (32): cratewise collection create, cratewise collection delete, cratewise collection list, Command-line reference, cratewise eval compare, cratewise eval download, cratewise eval run, cratewise groups add (+24 more)

### Community 57 - "beat_scores"
Cohesion: 0.15
Nodes (12): _beat_rules(), beat_scores(), danceability_score(), drum_presence(), energy_score(), genre_scores(), rule(), _mean() (+4 more)

### Community 58 - "export_collection"
Cohesion: 0.11
Nodes (17): collect_playlists(), export_collection(), _playlist_paths(), short_key(), track_metadata(), traktor_musical_key(), test_an_export_refreshes_files_written_before_the_rename(), test_an_export_refreshes_its_own_files_but_leaves_the_users_alone() (+9 more)

### Community 59 - "track_vectors"
Cohesion: 0.15
Nodes (4): _stack(), track_vectors(), embed_tracks(), TestPretrainedFeatureSet

### Community 60 - "EVALUATION.md"
Cohesion: 0.10
Nodes (28): Daily project work log, Dataset evals in GitHub Actions (cache limits), beat_misses report table (PR #33), Minor-loop key misread (relative major), Offbeat-grid four-to-the-floor fix (PR #34), 4/3 tempo error fix (PR #35, SLOWER_CONSISTENCY_FLOOR), Release process (version tag, draft release), Dataset eval baseline (datasets.md) (+20 more)

### Community 61 - "report.py"
Cohesion: 0.19
Nodes (13): eval_compare(), eval_run(), build(), compare(), _fmt(), _git_commit(), _jsonable(), load() (+5 more)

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

### Community 68 - "promote_candidate"
Cohesion: 0.14
Nodes (5): promote_candidate(), reject_candidate(), load_group_features(), TestPromoteCandidate, TestLoadGroupFeatures

### Community 69 - "tests/conftest.py"
Cohesion: 0.29
Nodes (6): config(), db(), no_torch(), missing(), rng(), temp_dir()

### Community 70 - "test_tag_storage.py"
Cohesion: 0.22
Nodes (7): payload(), tagged(), test_a_mood_filter_matches_whole_words_only(), test_counts_break_down_the_library(), test_saving_again_replaces(), test_tags_round_trip(), test_untagged_and_stale_tracks_need_tagging()

### Community 72 - "e2e/conftest.py"
Cohesion: 0.31
Nodes (4): cli_runner(), library_root(), music(), workspace()

### Community 73 - ".get_db_path"
Cohesion: 0.15
Nodes (4): data_dir(), env(), TestDataDir, TestPaths

### Community 74 - "display_name"
Cohesion: 0.15
Nodes (7): _energy_bounds(), _pattern_row(), _tag_line(), tags_find(), tags_show(), display_name(), TestDisplayName

### Community 75 - "test_tagging.py"
Cohesion: 0.11
Nodes (21): bar(), best_beat(), groove(), test_a_busy_snare_band_is_not_a_dembow_answer(), test_a_dembow_over_a_shaker_is_still_a_dembow(), test_a_four_to_the_floor_tracked_at_double_tempo_stays_one(), test_a_kick_on_every_beat_is_four_to_the_floor_outside_its_usual_tempos(), test_a_late_four_on_the_floor_with_a_busy_snare_band_is_not_a_break() (+13 more)

### Community 76 - ".section"
Cohesion: 0.15
Nodes (5): TestExtractorConfig, test_config_layers_profile_defaults_over_the_global_section(), test_extractor_config_carries_the_profile(), test_sample_sorting_weights_the_envelope(), test_user_overrides_beat_profile_defaults()

### Community 77 - "INSTALL.md"
Cohesion: 0.11
Nodes (15): FORMATS.md supported audio formats, Default scan extensions, librosa + FFmpeg decoding, Mixed format libraries, Prebuilt desktop installers (unsigned), MUSIC_CLUSTER_DB / MUSIC_CLUSTER_CONFIG overrides, Upgrading from 1.x (clustering-era migration), Frozen API Tauri sidecar (+7 more)

### Community 78 - "download.py"
Cohesion: 0.21
Nodes (7): download_fma(), download_giantsteps(), _fetch(), _md5(), _remote_size(), _unzip(), test_a_corrupt_preview_is_downloaded_again()

### Community 79 - "analyze_files"
Cohesion: 0.14
Nodes (5): analyze_files(), finish(), TestAnalyzeFiles, TestEmbedOnAnalyze, missing()

### Community 81 - "discover/+page.svelte"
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

### Community 82 - "test_library.py"
Cohesion: 0.17
Nodes (4): AnalysisResult, audio_tree(), fake_extraction(), TestAnalysisResult

### Community 83 - "CommitPlan"
Cohesion: 0.14
Nodes (5): CommitPlan, CommitResult, write_playlist(), get_relative_path(), TestGetRelativePath

### Community 84 - "make_icons.py"
Cohesion: 0.22
Nodes (6): icns_bytes(), ico_bytes(), main(), png_bytes(), render(), sample()

### Community 85 - "compilerOptions"
Cohesion: 0.14
Nodes (13): compilerOptions, allowJs, checkJs, esModuleInterop, forceConsistentCasingInFileNames, lib, moduleResolution, resolveJsonModule (+5 more)

### Community 86 - "fixtures.py"
Cohesion: 0.26
Nodes (5): main(), build_library(), import_and_fit(), tag(), write_track()

### Community 87 - "Tutorial: sort your first batch of new music"
Cohesion: 0.14
Nodes (20): cratewise analyze, cratewise config, cratewise fit, cratewise groups import-tree, cratewise review, cratewise sessions, cratewise sort, Sort session (open / committed) (+12 more)

### Community 88 - "TestSortSession"
Cohesion: 0.07
Nodes (6): client(), collection(), finish(), fitted(), TestDiscovery, TestSortSession

### Community 89 - "scripts"
Cohesion: 0.14
Nodes (14): scripts, build, check, check:watch, dev, format, format:check, lint (+6 more)

### Community 90 - "CLAUDE.md project instructions"
Cohesion: 0.09
Nodes (20): Claude graphify skill pointer (.claude/CLAUDE.md), graphify skill (/graphify), CLAUDE.md project instructions, graphify knowledge graph rules, Ponytail: simplest solution that works, Testing layers (unit, closed loop, UI unit, browser, screenshots), Writing rules (plain language, no em-dashes, one name per thing), Publishing guide (+12 more)

### Community 91 - "_require_collection"
Cohesion: 0.17
Nodes (9): create_group(), export_groups(), get_collection(), GroupRequest, list_groups(), _model_payload(), promote_candidate(), PromoteRequest (+1 more)

### Community 92 - "utils.ts"
Cohesion: 0.11
Nodes (26): clsx, tailwind-merge, clsx@^2.0.0, tailwind-merge@^2.2.0, { confidence, label = '' }, tone, boxes, icons (+18 more)

### Community 93 - "progress_bar"
Cohesion: 0.17
Nodes (4): check(), fit(), progress_bar(), test_progress_bar_starts_a_new_bar_for_a_second_pass()

### Community 96 - "cratewise apply"
Cohesion: 0.16
Nodes (12): cratewise apply, CLI conventions (--collection, --profile, --workers, recursion), cratewise groups file, cratewise undo, Commit dialog dry run, Overwrite backups for undo, Collection profile (music vs sample), 96-dimension feature vector (125 for samples) (+4 more)

### Community 97 - "steps"
Cohesion: 0.21
Nodes (12): steps, GH_TOKEN, steps, steps, env, id, if, name (+4 more)

### Community 98 - "with"
Cohesion: 0.17
Nodes (12): with, cache, cache-dependency-path, if-no-files-found, key, merge-multiple, name, node-version (+4 more)

### Community 99 - "build_site.py"
Cohesion: 0.26
Nodes (5): build(), load_values(), main(), placeholders(), render()

### Community 100 - "analyze_paths"
Cohesion: 0.15
Nodes (7): format_confidence(), review(), review_session(), samples_classify(), sort(), analyze_paths(), TestAnalyzePaths

### Community 101 - "package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^1.6.3, name, private, scripts, tauri, tauri:build (+3 more)

### Community 102 - "ui/package.json"
Cohesion: 0.11
Nodes (18): @fontsource/ibm-plex-sans, @fontsource/ibm-plex-sans-condensed, jsdom, prettier-plugin-svelte, svelte-eslint-parser, typescript, @vitest/coverage-v8, @fontsource/ibm-plex-sans@^5.3.0 (+10 more)

### Community 103 - "apply"
Cohesion: 0.25
Nodes (5): apply(), echo_error(), echo_plan(), groups_file(), run()

### Community 104 - "ApiError"
Cohesion: 0.09
Nodes (24): vitest, vitest@^2.1.9, audioCount, current, directories, error, loading, parent (+16 more)

### Community 105 - "settings/+page.svelte"
Cohesion: 0.13
Nodes (19): applyTheme(), DEFAULT_THEME, isDark(), parseTheme(), storedTheme(), Theme, THEME_KEY, config (+11 more)

### Community 107 - "TrackTags"
Cohesion: 0.27
Nodes (3): label_for(), TrackTags, test_energy_level_spans_one_to_ten()

### Community 108 - "eslint.config.js"
Cohesion: 0.18
Nodes (10): eslint-config-prettier, @eslint/js, eslint-plugin-svelte, globals, typescript-eslint, eslint-config-prettier@^9.1.2, @eslint/js@^9.39.5, eslint-plugin-svelte@^2.46.1 (+2 more)

### Community 109 - "json"
Cohesion: 0.16
Nodes (6): cli(), main(), test_a_suite_without_its_data_is_skipped_not_fatal(), test_eval_run_writes_a_report_and_compares_against_a_baseline(), _commands(), test_every_command_and_option_is_in_the_cli_doc()

### Community 110 - "inputs"
Cohesion: 0.20
Nodes (10): limit, trials, default, description, required, workflow_dispatch, default, description (+2 more)

### Community 111 - "render"
Cohesion: 0.36
Nodes (4): _hat(), _kick(), render(), _snare()

### Community 114 - "app.ts"
Cohesion: 0.18
Nodes (16): svelte, onChange(), activeCollection, activeCollectionId, collections, collectionsLoaded, groups, loadCollections() (+8 more)

### Community 115 - "with"
Cohesion: 0.22
Nodes (9): with, cache, cache-dependency-path, if-no-files-found, key, name, path, python-version (+1 more)

### Community 116 - ".prettierrc.json"
Cohesion: 0.22
Nodes (8): overrides, plugins, printWidth, semi, singleQuote, tabWidth, trailingComma, useTabs

### Community 117 - "_perform"
Cohesion: 0.29
Nodes (3): _perform(), PlannedAction, _take_back()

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

### Community 126 - "add_tracks_to_group"
Cohesion: 0.40
Nodes (3): add_tracks_to_group(), import_playlist_as_group(), ImportReport

### Community 128 - "serato_track_path"
Cohesion: 0.33
Nodes (3): serato_track_path(), _split_drive(), test_tracks_are_stored_relative_to_the_serato_folders_drive()

### Community 132 - "cratewise discover"
Cohesion: 0.24
Nodes (11): Candidate group, cratewise candidates, cratewise discover, Environment variables (MUSIC_CLUSTER_DB, MUSIC_CLUSTER_CONFIG, ANTHROPIC_API_KEY), cratewise samples classify, Discover screen (methods, candidates, keep as group), LLM naming setting, Samples walkthrough (+3 more)

### Community 134 - "ExportConflict"
Cohesion: 0.22
Nodes (4): ExportConflict, _is_our_export(), _refuse_foreign_files(), CratesEdited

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
Cohesion: 0.11
Nodes (15): data_dir(), fma(), folder_tree(), _giantsteps(), giantsteps_key(), giantsteps_tempo(), _read_fma_genres(), _read_fma_tracks() (+7 more)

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

### Community 153 - "@sveltejs/kit"
Cohesion: 0.40
Nodes (4): @sveltejs/kit, vite, @sveltejs/kit@^2.0.0, vite@^5.0.0

### Community 156 - "embedding"
Cohesion: 0.50
Nodes (4): default, description, required, embedding

### Community 157 - "evaluate"
Cohesion: 0.50
Nodes (4): name, runs-on, timeout-minutes, evaluate

### Community 158 - "suites"
Cohesion: 0.50
Nodes (4): suites, default, description, required

### Community 159 - "genre_folder"
Cohesion: 0.18
Nodes (3): genre_folder(), TestBrowse, TestErrors

### Community 160 - "+layout.ts"
Cohesion: 0.50
Nodes (3): prerender, ssr, trailingSlash

## Knowledge Gaps
- **44 isolated node(s):** `PATH`, `music-cluster`, `Overwrite backups for undo`, `cratewise command-line tool`, `Desktop app (review screen with previews and waveforms)` (+39 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1398 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Database` connect `Database` to `ensure_collection`, `prune_missing`, `Config`, `.upsert_track`, `fit_collection`, `api.py`, `run_discovery`, `serato.py`, `run_cli`, `.get_collection`, `test_api.py`, `get_db`, `djexport.py`, `sorting.py`, `get_context`, `organizer.py`, `plan_commit`, `command`, `file_group`, `cli.py`, `export_collection`, `track_vectors`, `groups.py`, `promote_candidate`, `tests/conftest.py`, `test_tag_storage.py`, `analyze_files`, `fixtures.py`, `_require_collection`, `expand_seeds`, `analyze_paths`, `tag_tracks`, `_perform`, `add_tracks_to_group`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 46 inferred relationships involving `Database` (e.g. with `_require_collection()` and `resolve_collection_or_exit()`) actually correct?**
  _`Database` has 46 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PATH`, `music-cluster`, `Overwrite backups for undo` to the rest of the system?**
  _44 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Database` be split into smaller, more focused modules?**
  _Cohesion score 0.04649947753396029 - nodes in this community are weakly interconnected._
- **Why does `Config` connect `Config` to `ensure_collection`, `.upsert_track`, `config_cmd`, `fit_collection`, `build_layout`, `api.py`, `run_discovery`, `run_cli`, `.get_collection`, `test_api.py`, `get_db`, `sorting.py`, `shutil`, `get_context`, `command`, `analysis.py`, `file_group`, `cli.py`, `track_vectors`, `groups.py`, `suggest_names`, `promote_candidate`, `tests/conftest.py`, `.get_db_path`, `.section`, `analyze_files`, `fixtures.py`, `expand_seeds`, `analyze_paths`, `is_available`, `tag_tracks`, `add_tracks_to_group`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `Config` (e.g. with `review_session()` and `_apply_llm_names()`) actually correct?**
  _`Config` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `ensure_collection` be split into smaller, more focused modules?**
  _Cohesion score 0.06363636363636363 - nodes in this community are weakly interconnected._