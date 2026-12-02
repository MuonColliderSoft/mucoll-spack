# Release Notes

Release notes for the [Muon Collider Spack package repository](https://github.com/MuonColliderSoft/mucoll-spack).

Each release corresponds to a git tag and a set of container images published by the CI.
The release version is also recorded in `packages/mucoll-stack/package.py` and the per-package
versions in `environments/mucoll-common/packages.yaml`.

The format is loosely based on [Keep a Changelog](https://keepachangelog.com/).

---

## [v3.3] — 2026-12-01

Fourth release of the **3.x series** (`mucoll-stack@3.3`). It moves `k4actstracking` from `main` to
the `00-08` tag and fixes the sim build against the current `acts` and `delphes` heads.

### Changed
- **`k4actstracking@00-08`** (was `main`). The tag includes
  [key4hep/k4ActsTracking#160](https://github.com/key4hep/k4ActsTracking/pull/160), so it builds
  against ACTS `main`. Highlights since `00-07`:
  - `GNNTrackFinder`: `WalkBestPredecessor` and `MinMeanEdgeScore` options for `"cc-and-walk"`
    track building ([key4hep/k4ActsTracking#162](https://github.com/key4hep/k4ActsTracking/pull/162)).
  - New `GreedyAmbiguityResolutionAlg`, `UnusedHitsAlg` and `SplitTrackRemovalAlg`
    ([key4hep/k4ActsTracking#156](https://github.com/key4hep/k4ActsTracking/pull/156),
    [#157](https://github.com/key4hep/k4ActsTracking/pull/157)).
  - Seeding fixes: space-point rho variance, optional mini-doublet requirement on double layers
    ([key4hep/k4ActsTracking#163](https://github.com/key4hep/k4ActsTracking/pull/163),
    [#167](https://github.com/key4hep/k4ActsTracking/pull/167)).
  - The first barrel layer of the outer tracker gets its own material receiver
    ([key4hep/k4ActsTracking#154](https://github.com/key4hep/k4ActsTracking/pull/154)): MAIA
    material maps made with `00-07` no longer load and have to be regenerated.
- **`edm4hep@1.3.1`** (was `1.3`): small fixes, same `podio@1.7:` requirement.
- **`.cherry-pick` no longer adds `k4geo@00-27`**: key4hep-spack has it now. It adds
  `edm4hep@1.3.1` (instead of `1.3`), which spack-packages does not have yet.
- **Zenodo archive is manual only** ([#117](https://github.com/MuonColliderSoft/mucoll-spack/pull/117)).
  The `Archive release on Zenodo` workflow runs only when started by hand with the release tag;
  publishing a release no longer starts the archive.

### Fixed
- **`import pythia8` works** in stacks built with `+gen`
  ([#119](https://github.com/MuonColliderSoft/mucoll-spack/pull/119)). `pythia8+python` installs its
  module as `lib/pythia8.so` rather than under `site-packages`, so the stack setup now adds the
  pythia8 `lib` directory to `PYTHONPATH`.
- **The sim build works with the current `acts@main` and `delphes@master`**
  ([#120](https://github.com/MuonColliderSoft/mucoll-spack/pull/120)).
  - New `acts` overlay that depends on `vecmem@1.28.0:` for `@main +gnn`. Since
    [acts-project/acts#6302](https://github.com/acts-project/acts/pull/6302) the GNN plugin sets up
    vecmem, but the builtin recipe only depends on it for `+traccc`.
  - New `delphes` overlay that, for `@master`, depends on `nlohmann-json` and adds its include
    directory to the `display7` dictionary. Delphes now builds the EVE7 web display when ROOT has
    `+root7+webgui`, and `ROOT/REveElement.hxx` includes `nlohmann/json.hpp`, which was not on
    `ROOT_INCLUDE_DIRS`.

### Still tracking a branch
Unchanged from v3.2 except for `k4actstracking`, which is now tagged:

- `k4fwcore@main`: the latest tag (`1.8`) does not have the `OverlayTiming` fix
  ([key4hep/k4FWCore#447](https://github.com/key4hep/k4FWCore/pull/447)).
- `k4reco@main`: `0.5.0` predates [key4hep/k4Reco#74](https://github.com/key4hep/k4Reco/pull/74) and
  [key4hep/k4Reco#75](https://github.com/key4hep/k4Reco/pull/75).
- `k4gaudipandora@main`: `0.5.0` predates
  [key4hep/k4GaudiPandora#51](https://github.com/key4hep/k4GaudiPandora/pull/51).
- `acts@main`: `k4actstracking@00-08` needs ACTS `>= 48.5.0` or `main`, and spack-packages only
  knows `acts@46.8.1`.
- `dd4hep@master`: `1.38` predates the C++23 CI and fixes such as the HepMC3 reader vertex units.
- `delphes@master`: spack-packages only has `3.5.0`, which predates the fixes for newer ROOT.

---

## [v3.2] — 2026-11-18

Third release of the **3.x series** (`mucoll-stack@3.2`). It moves the whole stack to **C++23 built
with gcc 14**, brings the MuColl vertex-detector digitiser back as a Gaudi algorithm, adds the key4hep
calorimeter/tracker digitisers and CLUE, turns ACORN back on, adds a `+cuda` variant, ships the
images as many smaller layers, and adds CI checks on what ends up in the images and on the physics.

### Added
- **`muoncvxddigitiser@0.5.0` in the `+sim` layer**, the first release of the MuonCVXDDigitiser port
  to Gaudi algorithms for Key4hep ([#115](https://github.com/MuonColliderSoft/mucoll-spack/pull/115)).
- **key4hep digitisers in the `+sim` layer**: `k4reccalorimeter` and `k4rectracker ~tracking`
  (which brings in `simsipm`) ([#110](https://github.com/MuonColliderSoft/mucoll-spack/pull/110)).
- **`k4clue` in the `+sim` layer** ([#83](https://github.com/MuonColliderSoft/mucoll-spack/pull/83)).
- **`+cuda` variant of `mucoll-stack`** ([#102](https://github.com/MuonColliderSoft/mucoll-spack/pull/102)).
  It requires `cuda` and builds `k4actstracking`, `py-torch` and `py-onnxruntime` with CUDA, and
  forwards `cuda_arch` to `acts` and `torch-scatter`. The published images stay CPU-only.
- **ACORN is back** ([#103](https://github.com/MuonColliderSoft/mucoll-spack/pull/103)) with a
  rewritten `acorn` recipe and updated `py-atlasify`, `py-class-resolver` and `py-trackml` recipes.
- **Image package checks** compare installed Ubuntu and Spack package names with reviewed baselines
  (`validation/image_packages/`, [#82](https://github.com/MuonColliderSoft/mucoll-spack/pull/82),
  [#92](https://github.com/MuonColliderSoft/mucoll-spack/pull/92),
  [#104](https://github.com/MuonColliderSoft/mucoll-spack/pull/104)).
  Unexpected additions or removals fail a check after the images are published, without blocking
  the images or the physics validation.
- **`py-onnxscript` in the `+ml` layer** (`py-onnxscript` and `py-onnx-ir` recipes from
  [spack/spack-packages#6948](https://github.com/spack/spack-packages/pull/6948)), so
  `torch.onnx.export` works with its default exporter (`dynamo=True` since PyTorch 2.9) instead of
  failing with `No module named 'onnxscript'`.
- **Physics benchmarks in the validation CI**
  ([#85](https://github.com/MuonColliderSoft/mucoll-spack/pull/85),
  [#94](https://github.com/MuonColliderSoft/mucoll-spack/pull/94)).
  - Pull requests run a fast, report-only pion chain (`physics-fast.yaml`, 10 events) against the
    freshly published sim image.
  - The full muon/electron/pion/photon matrix runs only on release tags. It attaches the
    per-particle histogram files to a draft GitHub release and publishes the plots to GitHub Pages.
  - Each run aggregates the per-study metrics with `mucoll-benchmarks`'
    `aggregate_metrics.py`. `validation/write_provenance.py` records the input sample, the image
    ID and platform, and the `mucoll-benchmarks` and `mucoll-spack` revisions.
  - The particle-gun inputs are flat in log(pT) and uniform in theta, replacing the fixed-pT samples.
  - Release validation resolves the head of `mucoll-benchmarks` `main` to one commit, used by every
    stage and particle. Manual runs can pick another branch, tag, or commit (`benchmarks-ref`).
  - Published histogram files embed their production record. Each release also carries per-particle
    metrics and a provenance file with the SHA-256 of every published file.
- **Citation and archiving**: `LICENSE` (Apache-2.0), `CITATION.cff`, `.zenodo.json` and a workflow
  that archives each published final release on Zenodo under the concept DOI, once the release
  carries its complete validation output
  ([#96](https://github.com/MuonColliderSoft/mucoll-spack/pull/96),
  [#97](https://github.com/MuonColliderSoft/mucoll-spack/pull/97)).
- **Repository hygiene**: pre-commit hooks (mixed line endings, trailing whitespace, `black`) with a
  CI workflow, a PR template with release-notes markers
  ([#106](https://github.com/MuonColliderSoft/mucoll-spack/pull/106)), and dependabot for the
  GitHub Actions.
- `scripts/purge_pkg_from_cache.{sh,fish}` delete every buildcache version of a package (with
  `--dryRun`).

### Changed
- **C++23 and gcc 14.** The whole stack is built with `cxxstd=23` (was 20) by the system `gcc-14`
  ([#114](https://github.com/MuonColliderSoft/mucoll-spack/pull/114)). Ubuntu's default gcc 13 does
  not fully support C++23 (it reports `__cplusplus` as `202100L`), so it is dropped from the base
  image. The per-package `cxxstd=20` requirements on `root`, `geant4`, `xrootd` and `acts` are gone.
- **Package versions.** Moved to tagged releases where one has everything we need:

  | Package | v3.1 | v3.2 |
  |---|---|---|
  | `edm4hep` | `1.1` | `1.3` |
  | `k4geo` | `0.26` | `00-27` (adds `MAIA_v1` with the realistic solenoid field, fixes MAIA/MuSIC/MuColl materials and beampipe) |
  | `k4simgeant4` | `main` | `0.1.0pre19` |
  | `k4clue` | – | `01-01-02` |
  | `k4reccalorimeter` | – | `0.1.0pre21` |
  | `k4rectracker` | – | `0.8.0 ~tracking` |
  | `muoncvxddigitiser` | – | `0.5.0` |
  | `lccontent` | latest | `5.1.1 +monitoring` |
  | `py-torch` | `@2.8:` | `@2.14:` |
  | `py-onnx` / `py-onnxruntime` | `@1.16:` / `@1.18:` | `1.17` / `1.22` (matched, see Fixed) |
  | `madgraph5amc` | – | `@3.5.9: +pythia8` |
  | `pythia8` | – | `+python+lhapdf+gzip` |

  spack-packages and key4hep-spack do not have `edm4hep@1.3` or `k4geo@00-27` yet, so `.cherry-pick`
  adds both versions (only when the recipe does not already have them).

  These packages still track a branch (see *Still tracking a branch* below): `acts`, `dd4hep`,
  `delphes`, `k4actstracking`, `k4fwcore`, `k4gaudipandora`, `k4reco`.
- **Smaller image layers** ([#111](https://github.com/MuonColliderSoft/mucoll-spack/pull/111)). The
  analysis and sim images no longer ship their spack install as one huge layer. A build stage
  installs the stack as before, then `Docker/split-install-tree.py` spreads the newly installed
  prefixes over 16 folders of similar size, and the published image copies each folder as its own
  layer (plus a small layer for the spack database). The sim image only adds prefixes that are not
  already in the analysis image. Image contents are unchanged.
- **LLVM is built inside the stack** instead of taken from the Ubuntu `llvm-20`/`clang-20`/`lld-20`
  packages as an external, so `py-numba`/`py-llvmlite` can use `llvm@22`. The build is slimmed down to fit the free GitHub runners:
  `build_type=Release`, host backend only, no `libLLVM.so`, and no
  clang/lldb/polly/mlir/flang/offload or runtimes. The images therefore no longer ship `clang`. A
  new `llvm` overlay recipe (`packages/llvm`) caps the parallel link jobs to avoid OOM kills and
  adds `~clang_tools_extra`/`~static_analyzer` switches for slimmer `+clang` builds.
- **`acorn` moved from `+sim` to `+ml`**, so it (and `py-torch-geometric`, `py-torch-scatter`, …)
  is now also part of the analysis image, which is built `+ml`.
- **`mucoll-stack` recipe cleanup** ([#105](https://github.com/MuonColliderSoft/mucoll-spack/pull/105)).
  Dropped direct dependencies that nothing uses or that are already
  pulled in: `torch-scatter` and `py-torch-scatter` (still brought in by `acts+gnn` and `acorn`),
  `onnx` (C++), `xgboost` (via `py-xgboost`) and `py-cppy`. Tools and Python packages are now
  `type="run"` dependencies. Removed the unused `MCIlcsoftpackage` helper (`mucoll_utils.py`), the
  obsolete `%gcc@8.3.1` conflict and commented-out code.
- **Local `torch-scatter` overlay reduced to a thin subclass** of the builtin recipe, which is a
  `CudaPackage` and gets `cuda_arch` forwarded from `mucoll-stack`. The overlay only builds it as
  C++20 (see Fixed).
- **ACTS is built without its examples and python bindings**
  ([#113](https://github.com/MuonColliderSoft/mucoll-spack/pull/113)): it is now required as
  `@main +dd4hep+json+edm4hep+geant4+hepmc3`, and the local `acts` overlay recipe is gone. The
  v3.1 material-mapping helpers (`ACTS_EXAMPLES_SCRIPTS`, the `Examples/Scripts/Python` scripts) are
  therefore no longer in the images.
- **Dropped the `py-fsspec +http` requirement.** With `acorn` in both roots, both already get `+http`.
- **Upstream patches dropped from `.cherry-pick`.** The spack-packages commit now pinned by
  key4hep-spack already includes every recipe and fix it used to pull in (`py-numba`, `py-llvmlite`,
  `llvm`, `geant4 ~examples`, `py-matplotlib`, `py-pytorch-lightning`, `py-uv-build`,
  `py-onnxscript`/`py-onnx-ir`, `py-onnxruntime`).
- **Fewer version pins in `mucoll-common`.** Dropped the `acorn` and `k4gen` pins (the latest `acorn`
  is now picked without one; `k4gen` is not in the stack) and the `python` version floor (`acts`
  already requires `python@3.12:`). The layered environment still concretizes without duplicate
  packages.

### Removed
- **Local `k4reco` fork** ([#108](https://github.com/MuonColliderSoft/mucoll-spack/pull/108)); the
  upstream recipe is used.
- **Local `acts` overlay** (see Changed), and the local `py-torch-cluster`, `py-torch-sparse`,
  `py-torch-spline-conv`, `py-onnx-ir` and `py-onnxscript` recipes, now all upstream.

### Fixed
- **Release images report their release version.** Builds from `v*` tags and `release/v*` branches
  pin `mucoll-stack` to that version. They previously reported the build date, because the dated
  nightly version sorts above every release number.
- **`torch-scatter` builds against current `py-torch` again.** `py-torch@2.14` headers require C++20,
  but upstream's `CMakeLists.txt` hardcodes `CMAKE_CXX_STANDARD 17`, overriding the recipe's
  `-DCMAKE_CXX_STANDARD=20`. The `packages/torch-scatter` overlay rewrites it before CMake runs.
- **`import onnx` and `import onnxruntime` in the same process no longer abort.** Both modules
  registered `onnx/onnx-ml.proto` in the shared `libprotobuf` ("File already exists in database"),
  which also broke `onnxruntime.quantization`. `protobuf` is now built static (`~shared`).
- **`py-onnx` matches `py-onnxruntime`.** `py-onnx` is pinned to 1.17, the ONNX version
  `onnxruntime@1.22` is built against. `py-onnx@1.19` wrote IR version 12 / opset 24 models by
  default, which `onnxruntime@1.22` refuses to load.
- **`+cuda` combinations of `mucoll-stack`.** `+sim~ml+cuda` failed to concretize (no `cuda_arch`
  reached `py-torch`), `~sim+cuda` pulled `acts`/`k4actstracking` into the analysis root, and
  `+sim~ml~cuda` could get a CUDA-enabled `py-torch`.
- **`vim` is back in the images** ([#81](https://github.com/MuonColliderSoft/mucoll-spack/issues/81)).
  It was dropped when the base image moved to `ubuntu:24.04`.
- **`py-matplotlib` builds with gcc LTO against a system make 4.3.** `.cherry-pick` takes the
  upstream `gmake` build dependency for `%gcc`
  ([spack/spack-packages#2526](https://github.com/spack/spack-packages/pull/2526)), so gcc's
  lto-wrapper gets a jobserver format its `make` understands instead of failing with
  `invalid --jobserver-auth string`.

### Still tracking a branch
These packages have no upstream tag yet that contains what the stack needs:

- `k4fwcore@main`: the latest tag (`1.8`) does not have the `OverlayTiming` fix that adds background
  `SimCalorimeterHit` energies to merged hits
  ([key4hep/k4FWCore#447](https://github.com/key4hep/k4FWCore/pull/447)).
- `k4reco@main`: after `0.5.0` came the `DDPlanarDigi` hit-time error
  ([key4hep/k4Reco#74](https://github.com/key4hep/k4Reco/pull/74)) and a fix for tracker IDs > 20
  ([key4hep/k4Reco#75](https://github.com/key4hep/k4Reco/pull/75)).
- `k4gaudipandora@main`: after `0.5.0` came the theta-energy calibration parameters
  ([key4hep/k4GaudiPandora#51](https://github.com/key4hep/k4GaudiPandora/pull/51)).
- `acts@main` and `k4actstracking@main`: the ACTS `v48.x` releases are cut from a branch that has
  diverged from `main`, and spack-packages only knows `acts@46.8.1`. `k4actstracking@00-07` needs
  [key4hep/k4ActsTracking#160](https://github.com/key4hep/k4ActsTracking/pull/160) to build against
  ACTS `main`.
- `dd4hep@master`: `1.38` predates the C++23 CI and fixes such as the HepMC3 reader vertex units.
- `delphes@master`: spack-packages only has `3.5.0`, which predates the fixes for newer ROOT.

---

## [v3.1] — 2026-08-13

Second release of the **3.x series** (`mucoll-stack@3.1`). It consolidates the layered build to two
images, removes the Marlin/ILCSoft/LCIO reconstruction chain in favour of the native key4hep path,
brings back the GNN tracking pipeline, and pins the stack to tagged key4hep/MuColl releases instead
of tracking `main`.

### Added
- **Event generators in the `sim` image.** New `+gen` variant pulling in `whizard +openloops`,
  `madgraph5amc`, and `pythia8`. The published `sim` layer is now built as `+sim+gen` — both the
  `mucoll-layered` environment and the CI (`amd64`/`arm64`).
- **`k4gaudipandora` in the `+sim` layer**, providing the Gaudi ↔ PandoraPFA interface that replaces
  the dropped `pandorapfa`/`marlin` path. It is required as `@0.3.0 ~ddkaltest`: `~ddkaltest` takes
  the track states already present on the input tracks instead of recomputing them at the
  calorimeter, which avoids the `k4reco +conformal_tracking` dependency (and with it LCIO).
- **ACTS overlay recipe** (`packages/acts`) so the material-mapping workflow of
  `k4ActsTracking/doc/material_mapping.md` actually works against `acts@main`: it passes the renamed
  `ACTS_BUILD_PYTHON_BINDINGS` / `ACTS_BUILD_EXAMPLES_ROOT` cmake options (the builtin package's
  names are silent no-ops on `main`), installs the `Examples/Scripts/Python` helper scripts, and
  exports `PYTHONPATH` / `ACTS_EXAMPLES_SCRIPTS`. ACTS is now required as
  `+dd4hep+json+edm4hep+examples+geant4+hepmc3+python cxxstd=20`.
- **GNN tracking pipeline back in the default build.** The stack requires
  `k4actstracking@00-05 +gnn`, which pulls `acts +gnn+onnx+torch` together with `py-torch` and
  `py-onnxruntime`. The pipeline is now selected by a variant on a tagged release rather than by
  a branch pin, and needs no ACORN (GNN4ITk) dependency.
- **Concretization CI now exercises the real image bootstrap.** `concretize-template.yaml` builds
  `Docker/Dockerfile.base --target concretize` instead of running inside the key4hep externals
  image, so it uses exactly the same pinned spack / spack-packages commits, key4hep-spack and local
  `.cherry-pick`, LLVM-20/rust externals and buildcache mirror that the published images use.
  Nothing is installed, so the check stays cheap while failing on exactly the concretization
  problems a real build would hit; the concretized spec is uploaded as `spec-<target>.log`.
- **Geant4 `examples` variant via cherry-pick.** `.cherry-pick` now cherry-picks the key4hep-spack
  commit that adds the `examples` variant to `geant4`, so the build can turn the examples off
  without vendoring a full local `geant4` recipe.

### Changed
- **Simplified the layered build from three images to two.** Collapsed the
  `analysis ⊂ sim ⊂ ml` chain into `analysis ⊂ sim`: the machine-learning tools (`+ml`) are now
  folded into the base analysis layer instead of shipping as a separate `mucoll-ml` image, and both
  the `analysis` and `sim` roots carry `+ml`. Removed the dedicated `+analysis` variant — the
  edm4hep/podio analysis stack is now the always-installed base of every layer. Moved `hepmc3`
  into the `+sim` layer. The roots are now `mucoll-stack~devtools+pytools+ml~sim` and
  `mucoll-stack~devtools+pytools+ml+sim+gen`.
- **Pinned the stack to tagged releases** rather than tracking upstream `main`: `edm4hep@1.1`,
  `k4fwcore@1.7`, `k4geo@0.26`, `k4gen@0.1pre16`, `k4gaudipandora@0.3.0`, `k4actstracking@00-05`,
  `k4reco@0.3` (new version added to the recipe and made preferred). `k4simgeant4` still tracks
  `@main`.
- **Physics-validation plotting moved to the `mucoll-benchmarks` python studies.** The plot step now
  runs `analysis/python/edm4hep/study_{tracks,seeds,hits}.py` (and `study_photons.py` for photons)
  instead of the retired `TrackingPlots` submodule (`RunAnalysis.C` -> `PlotAll.C`), which no longer
  exists upstream. The studies fuse ntuple writing and plotting into a single RDataFrame event loop,
  so there is no intermediate ntuple stage. `validation/RunAnalysis.conf` is replaced by
  `validation/plot_settings.sh`, whose settings can all be overridden from the environment.
- Pinned `numpy` (`@:2.2`, the numba-compatible ceiling), `py-sympy@1.13.3`, `eigen@3.4`,
  `py-fsspec +http` and `valgrind ~boost` in `packages.yaml` so the `analysis` and `sim` roots stay
  shareable under `unify: when_possible` — each of these otherwise forks the expensive
  `py-torch`/`onnxruntime` subtree across the two roots.
- Disabled Geant4 examples (`geant4 ~examples`) to trim the build, and dropped `+lcio` from the
  `dd4hep` and Whizard specs (now `whizard +openloops`).
- `k4geo` is still required as `~beampipe_stl` — it skips the network download of the FCC-ee MDI
  beampipe CAD, which MuColl does not use and which intermittently breaks the build. The variant
  itself now comes from upstream, so it no longer needs a local overlay to exist.

### Removed
- **Removed Marlin, ILCSoft, and LCIO from the stack.** Dropped the entire Marlin/ILCSoft
  reconstruction chain (`marlin`, `marlinreco`, `marlintrk`, `marlinutil`, `marlindd4hep`,
  `marlinfastjet`, `marlinkinfit*`, `pandorapfa`/`pandoraanalysis`, `gear`, `kaltest`/`ddkaltest`,
  `kitrack*`, `clicperformance`, `fcalclusterer`, `generalbrokenlines`, `aidatt`, `raida`, `sio`,
  `ced`/`cedviewer`, `garlic`, `lcfiplus`/`lcfivertex`, …) together with `k4marlinwrapper` and the
  `lcio` pin from the stack's direct dependencies, along with the now-unused `muoncvxddigitiser` and
  `mybibutils` recipes. Reconstruction is now driven entirely by the native key4hep/`k4reco` path
  (`k4geo` still pulls upstream `lcio`. The changes needed to avoid this will land later).
- Dropped the version requirements on `k4simdelphes` and `k4edm4hep2lcioconv`.
- **Dropped the local `k4geo`, `k4actstracking` and `k4gaudipandora` recipes** in favour of the
  upstream Spack packages, which now carry everything the overlays were adding (the `beampipe_stl`,
  `gnn` and `ddkaltest` variants). `packages/` is down to `acorn`, `acts`, `k4reco`, `mucoll-stack`,
  `pelican` and the python/ML helpers.
- Removed the `mucoll-release-debug` environment (and its entry from the concretization matrix).

---

## [v3.0] — 2026-06-20

First release of the **3.x series** (`mucoll-stack@3.0`) — a major restructuring of how the stack
is built and distributed.

### Added
- **Layered build and image chain.** The stack is organised as three nested root specs
  (`analysis ⊂ sim ⊂ ml`) concretized together under `unify: when_possible`, so every shared
  dependency resolves to a single hash and is installed only once. The CI publishes a chain of
  images that build on top of one another:
  - `mucoll-analysis-<os>` — minimal, edm4hep+podio analysis stack
    (`mucoll-stack+devtools+pytools+analysis`).
  - `mucoll-sim-<os>` — adds the simulation and reconstruction tools (`+sim`, pulls in
    `dd4hep+ddg4`, `geant4+data`).
  - `mucoll-ml-<os>` — adds the machine-learning stack (`+ml`).
- **Machine-learning layer.** New `+ml` variant pulling in a PyTorch-based stack: `py-torch`
  (+ `torch-scatter`, `py-torch-cluster`, `py-torch-sparse`, `py-torch-spline-conv`),
  `py-class-resolver`, `py-trackml`, and related tooling, with a GNN-enabled
  `k4actstracking@gnn` branch.
- **Full ACTS recipe** and ACORN integration for ML-based tracking.
- New/updated `mucoll`-namespaced packages: `acorn`, `k4reco`, `k4geo`, `muoncvxddigitiser`,
  `marlinmuonid`, `mybibutils`, `pelican`, `py-atlasify`.
- **Physics validation** workflow (`validation/`) tracking `mucoll-benchmarks` main, with
  geometry-driven configuration selection, gated on a multi-arch simulation manifest.

### Changed
- **Analysis layer built from a plain Ubuntu base** rather than the full key4hep image, trimming
  the footprint of the analysis-only image.
- Docker build consolidated to a small set of Dockerfiles (`Dockerfile.base`, `Dockerfile.layer`).
- Migrated to `cxxstd=20` and `build_type=RelWithDebInfo` as the default variants.
- Switched several components to upstream `main`/`master` branches: `k4fwcore`, `k4gen`,
  `k4marlinwrapper` handling, ACTS.
- Builds target both `x86_64` and `aarch64` (multi-arch images).
- Re-added `k4marlinwrapper` and `k4simgeant4` to the `+sim` layer (the latter provides the
  `GeoSvc` that the MAIA/MuColl reconstruction workflow loads at runtime).
- Added `ccache` as a build dependency.

### Removed
- Dropped `k4simdelphes`, the separate `lcgeo` package (replaced by `k4geo`), and `pytools`
  cherry-picks no longer needed.

### Fixed
- ML stack concretization on `aarch64`: pin `llvm@20` with stable `numba`/`llvmlite`, install
  `libzstd-dev`/`zlib1g-dev` so `py-llvmlite` links against the system LLVM, and work around
  LLVM OOM-kills by limiting build jobs.
- ACTS `fillGrid` `atPosition`→`at` patch (later resolved upstream).
- CI hardening: check out the PR head SHA for PR builds, avoid leaking GitHub tokens into final
  images, fix repository-name casing.

---

## [v2.11] — 2025-11-20

### Added
- `mybibutils` and `marlinmuonid` packages.
- Auto-setup of the stack environment on container start.

### Changed
- Updated `marlintrkprocessors` (multiple bug-fix bumps) and bumped to version 2.18.2.
- Track `k4fwcore@main`.
- Adjusted package types across recipes.

### Fixed
- ROOT C++ modules (`cxxmodules`) configuration.

---

## [v2.10.1] — 2025-10-27

### Fixed
- ROOT `cxxmodules` build issue.

## [v2.10] — 2025-10-13

### Added
- Initial machine-learning build step in the CI (later matured in the 3.x series).
- Target-architecture selection for multi-arch builds.

### Changed
- **Images built on top of the key4hep Docker image** instead of from scratch.
- Cleaned up the stack installation scripts and concretization CI.
- Picked up latest `actstracking` and `marlintrkprocessors`.

### Removed
- Dropped the standalone `lcgeo` package and `openloops`/`pytools` cherry-picks.

### Fixed
- Temporary workaround for the ONNX runtime.
- Hardened the image workflow against leaking GitHub tokens.

---

## [v2.9.8] — 2025-09-06

### Changed
- Build on top of the key4hep Docker image; specify target architectures.
- Picked up latest `actstracking` and `marlintrkprocessors`.

### Fixed
- Checksum fixes; repository-name casing fix; ONNX runtime workaround.

## [v2.9.7] — 2025-06-03

### Changed
- Pick up tagged base image from key4hep-dev-externals.

## [v2.9.6] — 2025-05-28

### Fixed
- Docker build and registry-credentials handling.

## [v2.9.5] — 2025-04-29

### Changed
- Use upstream LCIO; bump `dd4hep`, `cvxddigitiser`, `lcgeo`, and `k4geo` tags.
- Enable Pandora monitoring for debugging.

---

## [v2.9] — 2024-07-16

### Added
- Development instructions in the README.
- Spack environment view generation.

### Changed
- New versions of the ACTS processor and MarlinTrk processors.
- Latest ACTS and MarlinTrk processors in the release.

### Fixed
- `lcgeo` path definition; `dd4hep` `LD_LIBRARY_PATH` setup; ROOT and `lcgeo` library
  configuration in the run environment.

### Removed
- `xrootd`; `man-db` from `mucoll-stack`.

---

## [v2.8] — 2023-06-22

First tagged release of the 2.x series — Spack recipes for the Muon Collider software stack
(namespace `mucoll`) built on top of the key4hep stack.

---

[Unreleased]: https://github.com/MuonColliderSoft/mucoll-spack/compare/v3.1...main
[v3.1]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v3.1
[v3.0]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v3.0
[v2.11]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.11
[v2.10.1]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.10.1
[v2.10]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.10
[v2.9.8]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.9.8
[v2.9.7]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.9.7
[v2.9.6]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.9.6
[v2.9.5]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.9.5
[v2.9]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.9
[v2.8]: https://github.com/MuonColliderSoft/mucoll-spack/releases/tag/v2.8
