# Graph Report - music-cluster  (2026-12-08)

## Corpus Check
- 197 files · ~167,349 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 6)

## Summary
- 3684 nodes · 8556 edges · 157 communities (121 shown, 36 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 687 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `17eff283`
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
- BaseModel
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
- sorting.py
- vocabulary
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
- @playwright/test
- organizer.py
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
- get_db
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
- paths.ts
- main.rs
- promote_candidate
- tests/conftest.py
- test_tag_storage.py
- .fit
- eval/pretrained.py
- TestDataDir
- resolve
- test_tagging.py
- TestSortSession
- INSTALL.md
- _first_value
- analyze_files
- new_music
- discover/+page.svelte
- test_library.py
- get_relative_path
- make_icons.py
- compilerOptions
- capture.ts
- Tutorial: sort your first batch of new music
- TestSortSession
- scripts
- CLAUDE.md project instructions
- resolve_worker_count
- utils.ts
- progress_bar
- expand_seeds
- Suggestion
- cratewise apply
- steps
- with
- _from_filename
- analyze_paths
- package.json
- ui/package.json
- sort-workflow.spec.ts
- ApiError
- settings/+page.svelte
- TestTracks
- TrackTags
- commit_session
- json
- inputs
- render
- remove_serato_crates
- TestOneBigUnsortedPile
- notifications.ts
- with
- .prettierrc.json
- _pick
- describe_all
- music-cluster README
- build.yml
- eval.yml
- get_track_audio
- @sveltejs/vite-plugin-svelte
- fake_extraction
- RhythmProfile
- FakeAudio
- prune_missing
- beat_scores
- cratewise discover
- build
- on
- steps
- add_sidecar_to_appimage.sh
- TestAudioAndWaveform
- format_duration
- test_eval.py
- setup.ts
- plan
- release
- env
- on
- embedding
- evaluate
- suites
- TestErrors
- +layout.ts
- install-graphify.sh
- music-cluster

## God Nodes (most connected - your core abstractions)
1. `Database` - 156 edges
2. `Config` - 116 edges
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

## Communities (157 total, 36 thin omitted)

### Community 0 - "Database"
Cohesion: 0.05
Nodes (10): Database, _tag_clauses(), utc_now(), reject_candidate(), tag_tracks(), _now(), test_an_undo_log_from_before_backups_gains_the_column(), test_legacy_database_is_migrated() (+2 more)

### Community 1 - "ensure_collection"
Cohesion: 0.06
Nodes (20): create_group(), ensure_collection(), file_url_to_path(), find_collection(), import_folder_as_group(), import_folders_as_groups(), import_playlist_as_group(), ImportReport (+12 more)

### Community 2 - "samples.py"
Cohesion: 0.05
Nodes (36): get_track_sample_profile(), _audio_evidence(), audio_scores(), Category, classify(), classify_many(), classify_vector(), describe_for_display() (+28 more)

### Community 3 - "Config"
Cohesion: 0.06
Nodes (17): update_config(), config_cmd(), init(), Config, env(), is_available(), TestDefaults, TestExtractorConfig (+9 more)

### Community 4 - ".upsert_track"
Cohesion: 0.10
Nodes (18): populated(), add_track(), test_deleting_a_collection_cascades(), test_feature_matrix_drops_mismatched_dimensions(), test_feature_matrix_reports_only_what_it_found(), test_features_round_trip_exactly(), test_group_names_are_unique_per_collection(), test_model_round_trip() (+10 more)

### Community 5 - "media.py"
Cohesion: 0.06
Nodes (20): cached_waveform(), clear_waveform_memory_cache(), compute_waveform(), extract_artwork(), media_type_for(), parse_range_header(), _remember(), _resize_envelope() (+12 more)

### Community 6 - "fit_collection"
Cohesion: 0.07
Nodes (23): resolve_collection(), accept_all_confident(), create_session(), decide(), _default_session_name(), score_session(), incoming(), library() (+15 more)

### Community 7 - "FeatureExtractor"
Cohesion: 0.06
Nodes (16): _chroma_peak_count(), FeatureExtractor, _first_time_at_or_above(), _first_time_at_or_below(), _harmonic_support(), _onset_count(), _percussive_ratio(), aggregate_features() (+8 more)

### Community 8 - "numpy"
Cohesion: 0.08
Nodes (25): _align(), _analyze(), _band_onsets(), _busy_sixteenths(), _choose_downbeat(), _consistency(), _double(), _fold() (+17 more)

### Community 9 - "build_layout"
Cohesion: 0.06
Nodes (27): build_layout(), cosine_similarity(), describe_sample_vector(), describe_vector(), euclidean_distance(), _family_of_span(), family_weight_vector(), FeatureLayout (+19 more)

### Community 10 - "BaseModel"
Cohesion: 0.09
Nodes (17): add_group_members(), AddMembersRequest, BulkDecisionRequest, CollectionUpdate, ConfigUpdate, create_group(), decide_item(), decide_items() (+9 more)

### Community 11 - "ClusterEngine"
Cohesion: 0.08
Nodes (8): ClusterEngine, select_exemplars(), blobs(), TestCluster, TestConstruction, TestEstimateK, TestGranularity, TestSelectExemplars

### Community 12 - "vector_with"
Cohesion: 0.07
Nodes (19): audio_descriptors(), bpm_range_label(), dominant_genre(), group_stats(), _representative_bpm(), suggest_label(), tempo_band(), get() (+11 more)

### Community 13 - "cratewise/pretrained.py"
Cohesion: 0.18
Nodes (9): check(), _device(), embed_files(), load_model(), _loaded(), MissingDependency, ModelSpec, require() (+1 more)

### Community 14 - "run_discovery"
Cohesion: 0.15
Nodes (5): _apply_llm_names(), _build_candidates(), _default_run_name(), run_discovery(), TestRunDiscovery

### Community 15 - "serato.py"
Cohesion: 0.07
Nodes (33): _absolute(), ExportConflict, _safe_filename(), build_crate(), check_serato_dir(), _crate_name(), _crate_path(), CratesEdited (+25 more)

### Community 16 - "metrics.py"
Cohesion: 0.09
Nodes (21): accuracy(), auroc(), balanced_accuracy(), brier(), confusion_pairs(), expected_calibration_error(), macro_f1(), reliability() (+13 more)

### Community 17 - "with"
Cohesion: 0.05
Nodes (41): concurrency, cancel-in-progress, group, run, os, python-version, jobs, python (+33 more)

### Community 18 - "metadata.py"
Cohesion: 0.08
Nodes (12): folder_tree(), parse_key(), _parse_bpm(), _parse_year(), read_metadata(), parse_extensions(), test_real_site_builds_with_every_local_reference_present(), test_folder_tree_labels_by_subfolder() (+4 more)

### Community 19 - "run_cli"
Cohesion: 0.10
Nodes (5): run_cli(), TestConfigCommand, TestFoldersIAlreadyHave, TestInit, TestLibraryCommands

### Community 20 - "with"
Cohesion: 0.06
Nodes (39): concurrency, cancel-in-progress, group, run, env, NODE_VERSION, PYTHON_VERSION, jobs (+31 more)

### Community 21 - ".get_collection"
Cohesion: 0.15
Nodes (7): add_tracks_to_group(), fit_collection(), load_sorter(), test_fit_reports_separable_groups(), TestFitting, test_a_collections_profile_cannot_be_changed_by_update(), test_collections_carry_a_profile()

### Community 22 - "test_api.py"
Cohesion: 0.06
Nodes (13): client(), _tags(), test_a_group_colour_persists_without_marking_the_fit_stale(), test_audio_can_be_revalidated_rather_than_refetched(), test_dry_run_commit_writes_nothing(), test_fit_and_check(), test_saving_the_group_form_with_only_new_notes_keeps_the_fit(), test_tagging_runs_as_a_task() (+5 more)

### Community 23 - "get_db"
Cohesion: 0.07
Nodes (27): browse(), CollectionRequest, _compact_tags(), create_collection(), find_similar(), get_candidate_members(), get_collection(), get_config() (+19 more)

### Community 24 - "steps"
Cohesion: 0.06
Nodes (36): name, runs-on, steps, name, runs-on, steps, concurrency, cancel-in-progress (+28 more)

### Community 25 - "test_sample_profile.py"
Cohesion: 0.09
Nodes (18): bass(), build_pack(), chord(), described(), extractor(), hat(), kick(), pack() (+10 more)

### Community 26 - ".upsert_track"
Cohesion: 0.10
Nodes (20): make_centres(), seeded(), test_a_sample_track_reports_its_category_and_measurements(), test_info_reports_what_was_analysed_under_each_profile(), test_the_sample_view_of_a_music_only_track_is_a_404(), test_tracks_can_be_filtered_by_profile(), test_discovery_proposes_groups_that_can_be_promoted(), test_promoting_with_seeds_only_adds_the_exemplars() (+12 more)

### Community 27 - "library/+page.svelte"
Cohesion: 0.07
Nodes (31): pollTask(), analyze(), analyzeOpen, analyzePath, analyzeProfile, assignOpen, beatFilter, collection (+23 more)

### Community 28 - "run"
Cohesion: 0.17
Nodes (9): _probe(), _progress(), run(), _sorting(), _store(), _with_embedding(), test_a_failed_embedding_keeps_the_hand_feature_result(), test_only_missing_data_is_a_skip() (+1 more)

### Community 29 - "sorting.py"
Cohesion: 0.14
Nodes (7): commit_session(), _learn_from_commit(), pending_assignments(), plan_session_commit(), session_overview(), TestCommit, TestSessionOverview

### Community 32 - "groups/+page.svelte"
Cohesion: 0.07
Nodes (30): accuracyByGroup, collection, error, EXPORT_FORMATS, exportFormat, exporting, exportOpen, exportPath (+22 more)

### Community 33 - "shutil"
Cohesion: 0.06
Nodes (20): _git_commit(), main(), build(), main(), smoke_test(), write_test_tone(), main(), main() (+12 more)

### Community 34 - "pypi"
Cohesion: 0.06
Nodes (32): name, runs-on, steps, concurrency, cancel-in-progress, group, jobs, build (+24 more)

### Community 35 - "test_api_workflow.py"
Cohesion: 0.10
Nodes (5): TestConfig, TestFileGroup, TestInfo, TestPrune, TestSimilar

### Community 36 - "sort/[id]/+page.svelte"
Cohesion: 0.07
Nodes (28): filtered, {
    groups,
    onSelect,
    selectedId = null
  }, query, Group, acceptedCount, commitOpen, committing, current (+20 more)

### Community 37 - "test_eval.py"
Cohesion: 0.13
Nodes (17): Item, per_class(), tempo_accuracy(), beat_cases(), _beat_label_accuracy(), _beat_misses(), _by_genre(), _key_case() (+9 more)

### Community 38 - "get_context"
Cohesion: 0.07
Nodes (32): accept_confident(), analyze(), worker(), AnalyzeRequest, create_discovery_run(), worker(), create_session(), worker() (+24 more)

### Community 39 - "EmbeddingSpace"
Cohesion: 0.11
Nodes (8): EmbeddingSpace, labelled(), TestDescribe, TestFeatureWeights, TestFit, TestSupervision, TestTransform, TestEmbedding

### Community 40 - "GroupSorter"
Cohesion: 0.10
Nodes (3): GroupProfile, GroupSorter, _robust_scale()

### Community 41 - "@playwright/test"
Cohesion: 0.13
Nodes (11): @playwright/test, pile, repoRoot, uiDir, exportDir, repoRoot, crate, repoRoot (+3 more)

### Community 42 - "organizer.py"
Cohesion: 0.06
Nodes (36): data_dir(), _back_up(), _backup_folder(), CommitPlan, CommitResult, execute_plan(), _perform(), plan_commit() (+28 more)

### Community 43 - "command"
Cohesion: 0.07
Nodes (34): analyze(), apply(), candidates_cmd(), collection_create(), collection_delete(), collection_list(), discover(), echo_error() (+26 more)

### Community 44 - "Waveform.svelte"
Cohesion: 0.07
Nodes (46): progress, scrub(), attempt, bars, canvas, container, data, draw() (+38 more)

### Community 45 - "groups/[id]/+page.svelte"
Cohesion: 0.09
Nodes (27): { group, size = 'sm' }, CRATE_COLOR_NAMES, CRATE_COLORS, crateColor(), CrateColorName, crateColorName(), isCrateColor(), deleteOpen (+19 more)

### Community 46 - "analysis.py"
Cohesion: 0.08
Nodes (20): analyze(), analyze_one(), cache_path(), _code_fingerprint(), default_config(), _essentia_reference(), _signature(), _stamp() (+12 more)

### Community 47 - "make_vector"
Cohesion: 0.13
Nodes (15): SorterConfig, make_vector(), build_sorter(), test_a_moderately_distant_cluster_is_unmatched(), test_a_small_group_survives_beside_a_large_one(), test_distant_track_is_unmatched(), test_evaluate_flags_confusable_pairs(), test_evaluate_reports_perfect_separation() (+7 more)

### Community 48 - "tag"
Cohesion: 0.19
Nodes (18): tag(), bar(), descriptors(), groove(), test_a_four_to_the_floor_at_95_is_not_house(), test_a_key_is_only_reported_when_there_is_one(), test_a_steady_kick_at_124_is_danceable_and_a_pad_is_not(), test_a_straight_beat_is_not_groovy_and_a_swung_one_is() (+10 more)

### Community 49 - "find_audio_files"
Cohesion: 0.21
Nodes (5): compute_file_checksum(), find_audio_files(), TestChecksum, TestFindAudioFiles, touch()

### Community 50 - "api.ts"
Cohesion: 0.05
Nodes (56): beat, energyTone, { tags, compact = false }, percent, { task, label = '' }, del(), get(), post() (+48 more)

### Community 51 - "pytest"
Cohesion: 0.15
Nodes (14): _tag_one(), job(), analyze(), tag_audio(), test_a_broken_kick_keeps_its_tempo(), test_a_dotted_eighth_riff_does_not_speed_up_the_tempo(), test_a_pad_is_beatless(), test_a_slow_backbeat_is_not_doubled() (+6 more)

### Community 52 - "file_group"
Cohesion: 0.14
Nodes (4): run(), _with_json(), file_group(), TestFileGroup

### Community 53 - "sorting_sim.py"
Cohesion: 0.13
Nodes (16): _baselines(), find_tempo_column(), _log_uniform(), NotEnoughData, _novelty_scores(), simulate(), SimulationSettings, _split_by_artist() (+8 more)

### Community 54 - "get_db"
Cohesion: 0.18
Nodes (12): check_collection(), delete_collection(), delete_discovery_run(), delete_group(), delete_session(), export_groups(), get_db(), list_groups() (+4 more)

### Community 55 - "cli.py"
Cohesion: 0.07
Nodes (17): _coerce(), collection(), _energy_bounds(), eval_group(), format_confidence(), groups(), _pattern_row(), review() (+9 more)

### Community 56 - "Command-line reference"
Cohesion: 0.07
Nodes (32): cratewise collection create, cratewise collection delete, cratewise collection list, Command-line reference, cratewise eval compare, cratewise eval download, cratewise eval run, cratewise groups add (+24 more)

### Community 57 - "beat_scores"
Cohesion: 0.09
Nodes (18): _beat_rules(), danceability_score(), describe_audio(), drum_presence(), energy_score(), estimate_key(), genre_from_tag(), genre_scores() (+10 more)

### Community 58 - "export_collection"
Cohesion: 0.07
Nodes (29): build_rekordbox_xml(), build_traktor_nml(), collect_playlists(), export_collection(), _is_our_export(), _is_windows_path(), _kind(), _playlist_paths() (+21 more)

### Community 59 - "track_vectors"
Cohesion: 0.11
Nodes (7): _stack(), load_group_features(), track_vectors(), embed_tracks(), normalize(), TestLoadGroupFeatures, TestPretrainedFeatureSet

### Community 60 - "EVALUATION.md"
Cohesion: 0.10
Nodes (28): Daily project work log, Dataset evals in GitHub Actions (cache limits), beat_misses report table (PR #33), Minor-loop key misread (relative major), Offbeat-grid four-to-the-floor fix (PR #34), 4/3 tempo error fix (PR #35, SLOWER_CONSISTENCY_FLOOR), Release process (version tag, draft release), Dataset eval baseline (datasets.md) (+20 more)

### Community 61 - "report.py"
Cohesion: 0.20
Nodes (12): eval_compare(), eval_run(), build(), compare(), _fmt(), _jsonable(), load(), markdown() (+4 more)

### Community 62 - "TestImportAndFit"
Cohesion: 0.09
Nodes (4): genre_folder(), TestBrowse, TestImportAndFit, TestCollections

### Community 63 - "groups.py"
Cohesion: 0.06
Nodes (9): _startup_volume_name(), profile_of(), sorter_config_for(), TaggingResult, _is_inside(), Term, get_file_info(), TestPendingAssignments (+1 more)

### Community 64 - "discover/[id]/+page.svelte"
Cohesion: 0.07
Nodes (54): onChange(), activeCollection, activeCollectionId, collections, collectionsLoaded, groups, loadCollections(), loadGroups() (+46 more)

### Community 65 - "suggest_names"
Cohesion: 0.09
Nodes (10): _parse(), prompt_for(), _render(), _render_samples(), suggest_names(), FakeMessages, install_fake_anthropic(), TestParse (+2 more)

### Community 66 - "paths.ts"
Cohesion: 0.15
Nodes (16): run, ScreenRecord, files(), globalTeardown(), pushProblems(), API_PORT, apiBase, here (+8 more)

### Community 67 - "main.rs"
Cohesion: 0.13
Nodes (8): api_base(), ApiBase, ApiProcess, free_port(), main(), shutdown(), SIDECAR, start_api()

### Community 69 - "tests/conftest.py"
Cohesion: 0.29
Nodes (6): config(), db(), no_torch(), missing(), rng(), temp_dir()

### Community 70 - "test_tag_storage.py"
Cohesion: 0.14
Nodes (11): test_analysis_tags_music_as_it_goes(), test_tracks_analysed_before_tagging_can_be_tagged_later(), _write(), payload(), tagged(), test_a_mood_filter_matches_whole_words_only(), test_counts_break_down_the_library(), test_deleting_a_track_deletes_its_tags() (+3 more)

### Community 72 - "eval/pretrained.py"
Cohesion: 0.14
Nodes (6): cache_path(), embed(), decode(), _pool(), windows(), test_embeddings_pool_windows_and_are_cached()

### Community 74 - "resolve"
Cohesion: 0.16
Nodes (10): resolve(), _warn_fallback(), test_a_model_returning_the_wrong_row_count_fails(), test_a_model_that_cannot_load_says_how_to_sort_without_it(), test_an_unknown_feature_set_is_refused_even_without_torch(), missing(), test_ast_falls_back_to_hand_features_without_torch(), missing() (+2 more)

### Community 75 - "test_tagging.py"
Cohesion: 0.13
Nodes (11): best_beat(), test_a_dembow_over_a_shaker_is_still_a_dembow(), test_a_four_to_the_floor_tracked_at_double_tempo_stays_one(), test_a_kick_on_every_beat_is_four_to_the_floor_outside_its_usual_tempos(), test_a_late_four_on_the_floor_with_a_busy_snare_band_is_not_a_break(), test_a_sparse_bar_at_drum_and_bass_tempo_is_not_a_four_to_the_floor(), test_beat_type_survives_a_wrong_downbeat(), test_each_groove_reads_as_itself() (+3 more)

### Community 77 - "INSTALL.md"
Cohesion: 0.11
Nodes (15): FORMATS.md supported audio formats, Default scan extensions, librosa + FFmpeg decoding, Mixed format libraries, Prebuilt desktop installers (unsigned), MUSIC_CLUSTER_DB / MUSIC_CLUSTER_CONFIG overrides, Upgrading from 1.x (clustering-era migration), Frozen API Tauri sidecar (+7 more)

### Community 78 - "_first_value"
Cohesion: 0.27
Nodes (3): _first_value(), FakeTags, TestFirstValue

### Community 79 - "analyze_files"
Cohesion: 0.13
Nodes (5): analyze_files(), finish(), TestAnalyzeFiles, TestEmbedOnAnalyze, missing()

### Community 81 - "discover/+page.svelte"
Cohesion: 0.06
Nodes (35): @fontsource/ibm-plex-mono, lucide-svelte, dependencies, @fontsource/ibm-plex-mono@^5.3.0, lucide-svelte@^0.469.0, {
    title = 'Something went wrong',
    message = '',
    onRetry = undefined
  }, { message = 'Loading...', compact = false }, links (+27 more)

### Community 82 - "test_library.py"
Cohesion: 0.17
Nodes (4): AnalysisResult, audio_tree(), fake_extraction(), TestAnalysisResult

### Community 84 - "make_icons.py"
Cohesion: 0.21
Nodes (6): icns_bytes(), ico_bytes(), main(), png_bytes(), render(), sample()

### Community 85 - "compilerOptions"
Cohesion: 0.14
Nodes (13): compilerOptions, allowJs, checkJs, esModuleInterop, forceConsistentCasingInFileNames, lib, moduleResolution, resolveJsonModule (+5 more)

### Community 86 - "capture.ts"
Cohesion: 0.26
Nodes (9): capture(), Problem, record(), settle(), Shot, ShotOptions, slug(), test (+1 more)

### Community 87 - "Tutorial: sort your first batch of new music"
Cohesion: 0.14
Nodes (20): cratewise analyze, cratewise config, cratewise fit, cratewise groups import-tree, cratewise review, cratewise sessions, cratewise sort, Sort session (open / committed) (+12 more)

### Community 88 - "TestSortSession"
Cohesion: 0.13
Nodes (5): client(), collection(), finish(), fitted(), TestDiscovery

### Community 89 - "scripts"
Cohesion: 0.14
Nodes (14): scripts, build, check, check:watch, dev, format, format:check, lint (+6 more)

### Community 90 - "CLAUDE.md project instructions"
Cohesion: 0.09
Nodes (20): Claude graphify skill pointer (.claude/CLAUDE.md), graphify skill (/graphify), CLAUDE.md project instructions, graphify knowledge graph rules, Ponytail: simplest solution that works, Testing layers (unit, closed loop, UI unit, browser, screenshots), Writing rules (plain language, no em-dashes, one name per thing), Publishing guide (+12 more)

### Community 91 - "resolve_worker_count"
Cohesion: 0.24
Nodes (6): key_accuracy(), run_keys(), subset(), resolve_worker_count(), test_key_accuracy_skips_unannotated_tracks(), TestResolveWorkerCount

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

### Community 100 - "analyze_paths"
Cohesion: 0.40
Nodes (3): analyze_paths(), test_samples_are_not_tagged(), TestAnalyzePaths

### Community 101 - "package.json"
Cohesion: 0.18
Nodes (11): description, devDependencies, @tauri-apps/cli@^1.6.3, name, private, scripts, tauri, tauri:build (+3 more)

### Community 102 - "ui/package.json"
Cohesion: 0.05
Nodes (53): autoprefixer, concurrently, eslint, eslint-config-prettier, @eslint/js, eslint-plugin-svelte, @fontsource/ibm-plex-sans, @fontsource/ibm-plex-sans-condensed (+45 more)

### Community 103 - "sort-workflow.spec.ts"
Cohesion: 0.29
Nodes (5): audio(), newMusic, playingPast(), repoRoot, uiDir

### Community 104 - "ApiError"
Cohesion: 0.10
Nodes (23): vitest, audioCount, current, directories, error, loading, parent, { value = $bindable(''), label = 'Folder' } (+15 more)

### Community 105 - "settings/+page.svelte"
Cohesion: 0.13
Nodes (19): applyTheme(), DEFAULT_THEME, isDark(), parseTheme(), storedTheme(), Theme, THEME_KEY, config (+11 more)

### Community 107 - "TrackTags"
Cohesion: 0.27
Nodes (3): label_for(), TrackTags, test_energy_level_spans_one_to_ten()

### Community 109 - "json"
Cohesion: 0.08
Nodes (16): cli(), main(), build(), load_values(), main(), placeholders(), render(), test_a_suite_without_its_data_is_skipped_not_fatal() (+8 more)

### Community 110 - "inputs"
Cohesion: 0.20
Nodes (10): limit, trials, default, description, required, workflow_dispatch, default, description (+2 more)

### Community 111 - "render"
Cohesion: 0.36
Nodes (4): _hat(), _kick(), render(), _snare()

### Community 114 - "notifications.ts"
Cohesion: 0.18
Nodes (12): svelte, {
    icon,
    title,
    description = '',
    children
  }, {
    open = $bindable(false),
    title = '',
    description = '',
    size = 'md',
    children,
    footer
  }, widths, icons, tones, dismiss(), Notification (+4 more)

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

### Community 131 - "beat_scores"
Cohesion: 0.14
Nodes (6): beat_scores(), _Groove, test_a_busy_snare_band_is_not_a_dembow_answer(), test_a_two_step_is_not_a_four_to_the_floor_at_the_same_tempo(), test_half_time_needs_a_dance_tempo(), test_no_pattern_is_beatless()

### Community 132 - "cratewise discover"
Cohesion: 0.24
Nodes (11): Candidate group, cratewise candidates, cratewise discover, Environment variables (MUSIC_CLUSTER_DB, MUSIC_CLUSTER_CONFIG, ANTHROPIC_API_KEY), cratewise samples classify, Discover screen (methods, candidates, keep as group), LLM naming setting, Samples walkthrough (+3 more)

### Community 135 - "build"
Cohesion: 0.29
Nodes (7): name, needs, runs-on, strategy, build, fail-fast, matrix

### Community 136 - "on"
Cohesion: 0.29
Nodes (7): on, pull_request, push, workflow_dispatch, paths, branches, tags

### Community 137 - "steps"
Cohesion: 0.29
Nodes (7): steps, id, if, name, run, timeout-minutes, uses

### Community 145 - "test_eval.py"
Cohesion: 0.10
Nodes (13): _giantsteps(), giantsteps_key(), giantsteps_tempo(), key_score(), test_an_embedding_needs_a_sorting_suite_and_is_checked_after_the_suites(), test_analysis_cache_retries_failures_and_follows_the_code(), test_beat_genre_accuracy_counts_only_unambiguous_genres(), test_datasets_downloaded_before_the_rename_are_still_found() (+5 more)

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
- **44 isolated node(s):** `PATH`, `music-cluster`, `cratewise command-line tool`, `Desktop app (review screen with previews and waveforms)`, `Installation (installers, FFmpeg, source)` (+39 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1399 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Database` connect `Database` to `ensure_collection`, `prune_missing`, `Config`, `.upsert_track`, `fit_collection`, `run_discovery`, `serato.py`, `run_cli`, `.get_collection`, `test_api.py`, `get_db`, `.upsert_track`, `sorting.py`, `shutil`, `get_context`, `organizer.py`, `command`, `file_group`, `get_db`, `cli.py`, `export_collection`, `track_vectors`, `groups.py`, `promote_candidate`, `tests/conftest.py`, `test_tag_storage.py`, `analyze_files`, `expand_seeds`, `analyze_paths`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 46 inferred relationships involving `Database` (e.g. with `_require_collection()` and `resolve_collection_or_exit()`) actually correct?**
  _`Database` has 46 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PATH`, `music-cluster`, `cratewise command-line tool` to the rest of the system?**
  _44 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Database` be split into smaller, more focused modules?**
  _Cohesion score 0.04727491719361638 - nodes in this community are weakly interconnected._
- **Why does `Config` connect `Config` to `Database`, `ensure_collection`, `fit_collection`, `build_layout`, `run_discovery`, `run_cli`, `.get_collection`, `test_api.py`, `get_db`, `.upsert_track`, `sorting.py`, `shutil`, `get_context`, `command`, `analysis.py`, `file_group`, `get_db`, `cli.py`, `track_vectors`, `groups.py`, `suggest_names`, `promote_candidate`, `tests/conftest.py`, `TestDataDir`, `analyze_files`, `expand_seeds`, `analyze_paths`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `Config` (e.g. with `review_session()` and `_apply_llm_names()`) actually correct?**
  _`Config` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Should `ensure_collection` be split into smaller, more focused modules?**
  _Cohesion score 0.05721153846153846 - nodes in this community are weakly interconnected._