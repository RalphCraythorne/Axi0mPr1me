#!/usr/bin/env bash
# FILE: menu_router_tests/menu/009.42_RUN_MENU_TESTS.sh
# FILE ID: 009.42
# WHAT THIS FILE DOES: Exports the exact tested commit, builds a wheel in a separate pinned build environment, installs offline and runs Phase 1, router and menu suites.
# SPECIFICATION AUTHORITY: Owner-approved Project/Program Menu final plan and the owner's installed-package build/test overrides.
# MSSV_DOCUMENT: 003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: 2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0063
# COMPONENT_ID_AND_RESPONSIBILITY: Legacy Item 009 Ubuntu TEST_ONLY runner retained pending owner removal decision; do not execute as a test target.
# PLATFORM_DISPOSITION: Ubuntu: NOT_SUPPORTED by owner decision, not tested.
# REMOVAL_CANDIDATE: Retain this file during the current sweep; owner approval is required before deletion.
# IMPLEMENTATION_SCOPE: TEST_ONLY
set -uo pipefail

EXPECTED_COMMIT=""
PYTHON_EXE=""
REPO_ROOT=""
LOG_DIR="${HOME}/_AUDIT_OUT/runs"
ROUTER_TESTS_PATH="menu_router_tests/router"
MENU_TESTS_PATH="menu_router_tests/menu"
KEEP_TEMP=0

# Pinned tooling. Network is used only to prepare the temporary build environment
# and download pytest wheels. Tests themselves run offline in a clean venv.
PINNED_PIP="26.3.1"
PINNED_BUILD="1.6.1"
PINNED_SETUPTOOLS="84.2.1"
PINNED_WHEEL="0.48.0"
PINNED_PACKAGING="25.0"
PINNED_PYPROJECT_HOOKS="1.2.0"
PINNED_PYTEST="8.4.2"

usage() {
  cat <<'EOF'
Usage:
  bash run_axiompr1me_tests.sh \
    --expected-commit <40-hex-SHA> \
    --python /absolute/path/to/python3.11-or-newer \
    [--repo-root /absolute/path/to/repository] \
    [--log-dir /absolute/path/to/logs] \
    [--router-tests-path menu_router_tests/router] \
    [--menu-tests-path menu_router_tests/menu] \
    [--keep-temp]

The runner requires a clean Git worktree at exactly --expected-commit.
EOF
}

while (($#)); do
  case "$1" in
    --expected-commit) EXPECTED_COMMIT="${2:?missing commit SHA}"; shift 2 ;;
    --python) PYTHON_EXE="${2:?missing Python path}"; shift 2 ;;
    --repo-root) REPO_ROOT="${2:?missing repository path}"; shift 2 ;;
    --log-dir) LOG_DIR="${2:?missing log directory}"; shift 2 ;;
    --router-tests-path) ROUTER_TESTS_PATH="${2:?missing router test path}"; shift 2 ;;
    --menu-tests-path) MENU_TESTS_PATH="${2:?missing menu test path}"; shift 2 ;;
    --keep-temp) KEEP_TEMP=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "BLOCKED: unknown argument $1" >&2; usage; exit 2 ;;
  esac
done

if [[ ! "$EXPECTED_COMMIT" =~ ^[0-9a-fA-F]{40}$ ]]; then
  echo "BLOCKED: --expected-commit must be a full 40-character SHA." >&2
  exit 2
fi
if [[ "$PYTHON_EXE" != /* || ! -x "$PYTHON_EXE" ]]; then
  echo "BLOCKED: --python must be an existing full absolute executable path." >&2
  exit 2
fi
if [[ "$LOG_DIR" != /* ]]; then
  echo "BLOCKED: --log-dir must be an absolute path." >&2
  exit 2
fi

if [[ -z "$REPO_ROOT" ]]; then
  REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "BLOCKED: current directory is not inside a Git repository." >&2
    exit 2
  }
fi
REPO_ROOT="$(cd "$REPO_ROOT" 2>/dev/null && pwd -P)" || {
  echo "BLOCKED: repository directory cannot be resolved." >&2
  exit 2
}

actual_head="$(git -C "$REPO_ROOT" rev-parse HEAD 2>/dev/null)" || {
  echo "BLOCKED: cannot read Git HEAD." >&2; exit 2;
}
if [[ "$actual_head" != "${EXPECTED_COMMIT,,}" ]]; then
  echo "WRONG_HEAD: expected ${EXPECTED_COMMIT,,}; found $actual_head. No tests were run."
  exit 2
fi
if [[ -n "$(git -C "$REPO_ROOT" status --porcelain --untracked-files=all 2>/dev/null)" ]]; then
  echo "DIRTY_WORKTREE: use a clean disposable worktree. No tests were run."
  exit 2
fi

python_version="$($PYTHON_EXE -c 'import sys; print("%d.%d.%d" % sys.version_info[:3])' 2>&1)" || {
  echo "BLOCKED: selected Python interpreter failed: $python_version" >&2; exit 2;
}
if ! "$PYTHON_EXE" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)' >/dev/null 2>&1; then
  echo "BLOCKED: Python 3.11 or newer is required; found $python_version."
  exit 2
fi

LOG_DIR="$(realpath -m "$LOG_DIR")" || { echo "BLOCKED: cannot resolve log directory." >&2; exit 2; }
case "${LOG_DIR%/}/" in
  "${REPO_ROOT%/}/"*) echo "BLOCKED: log directory must be outside the Git worktree." >&2; exit 2 ;;
esac
mkdir -p "$LOG_DIR" || { echo "BLOCKED: cannot create log directory." >&2; exit 2; }

RUN_RECORDS=()
RUN_STATUS="PASS"
TEMP_ROOT="$(mktemp -d "${TMPDIR:-/tmp}/axiompr1me-chat4.XXXXXXXX")" || {
  echo "BLOCKED: could not create temporary run directory." >&2; exit 2;
}
cleanup() {
  if (( KEEP_TEMP )); then
    echo "TEMP_RETAINED=$TEMP_ROOT"
  else
    rm -rf -- "$TEMP_ROOT"
    echo "TEMP_CLEANED=True"
  fi
}
trap cleanup EXIT

log_stamp() { date -u +%Y%m%dT%H%M%S%N; }

run_logged() {
  local name="$1"; local workdir="$2"; shift 2
  local stamp log rc sha
  stamp="$(log_stamp)"
  log="${LOG_DIR}/${name}_${stamp}_$$.log"
  echo "RUN=$name"
  echo "COMMAND=$*"
  (
    cd "$workdir" || exit 125
    "$@"
  ) 2>&1 | tee "$log"
  rc=${PIPESTATUS[0]}
  printf '\nEXIT_CODE=%s\n' "$rc" >> "$log"
  sha="$(sha256sum "$log" | awk '{print $1}')"
  echo "RUN=$name EXIT_CODE=$rc LOG=$log SHA256=$sha"
  RUN_RECORDS+=("$name|$rc|$log|$sha")
  return "$rc"
}

run_pytest_suite() {
  local name="$1"; local relpath="$2"; local source_root="$3"
  local test_python="$4"; local pytest_config="$5"
  local stamp log junit rc counts collected failures errors skipped status sha
  if [[ ! -d "${source_root}/${relpath}" ]]; then
    echo "BLOCKED: required test directory is absent: $relpath" >&2
    return 1
  fi
  stamp="$(log_stamp)"
  log="${LOG_DIR}/${name}_${stamp}_$$.log"
  junit="${LOG_DIR}/${name}_${stamp}_$$.junit.xml"
  local -a args=( -m pytest -c "$pytest_config" -q -ra -p no:cacheprovider
                  "--junitxml=$junit" "$relpath" )
  echo "RUN=$name"
  echo "COMMAND=$test_python ${args[*]}"
  (
    cd "$source_root" || exit 125
    "$test_python" "${args[@]}"
  ) 2>&1 | tee "$log"
  rc=${PIPESTATUS[0]}

  collected="NOT_REPORTED"; failures="NOT_REPORTED"; errors="NOT_REPORTED"; skipped="NOT_REPORTED"
  if [[ -f "$junit" ]]; then
    counts="$("$test_python" - "$junit" <<'PY'
import sys
import xml.etree.ElementTree as ET
root = ET.parse(sys.argv[1]).getroot()
suites = list(root.iter("testsuite"))
if not suites:
    raise SystemExit(1)
keys = ("tests", "failures", "errors", "skipped")
print(" ".join(str(sum(int(s.get(k, "0")) for s in suites)) for k in keys))
PY
    )" || counts=""
    if [[ -n "$counts" ]]; then
      read -r collected failures errors skipped <<< "$counts"
    fi
  fi

  status="FAIL"
  if [[ "$rc" == "0" && "$collected" =~ ^[0-9]+$ ]]; then status="PASS"; fi
  {
    printf '\nPYTEST_EXIT_CODE=%s\n' "$rc"
    printf 'COLLECTED_TESTS=%s\n' "$collected"
    printf 'FAILURES=%s\n' "$failures"
    printf 'ERRORS=%s\n' "$errors"
    printf 'SKIPPED=%s\n' "$skipped"
    printf 'RUN_STATUS=%s\n' "$status"
  } >> "$log"
  sha="$(sha256sum "$log" | awk '{print $1}')"
  echo "RUN=$name STATUS=$status PYTEST_EXIT_CODE=$rc COLLECTED_TESTS=$collected LOG=$log SHA256=$sha"
  RUN_RECORDS+=("$name|$rc|$collected|$status|$log|$sha")
  [[ "$status" == "PASS" ]]
}

SOURCE_ROOT="${TEMP_ROOT}/source"
ARCHIVE="${TEMP_ROOT}/source.zip"
BUILD_VENV="${TEMP_ROOT}/build-venv"
TEST_VENV="${TEMP_ROOT}/test-venv"
WHEELHOUSE="${TEMP_ROOT}/wheelhouse"
DIST="${TEMP_ROOT}/dist"
PYTEST_CONFIG="${TEMP_ROOT}/pytest.ini"
mkdir -p "$SOURCE_ROOT" "$WHEELHOUSE" "$DIST"

printf 'REPOSITORY=%s\nEXPECTED_COMMIT=%s\nVERIFIED_HEAD=%s\nPYTHON_EXE=%s\nPYTHON_VERSION=%s\n' \
  "$REPO_ROOT" "$EXPECTED_COMMIT" "$actual_head" "$PYTHON_EXE" "$python_version"
echo 'PHASE2=NOT_TESTED (the repository Step B guard remains BLOCKED; this runner does not bypass it).'

overall_rc=0

run_logged 'git-archive' "$REPO_ROOT" git -C "$REPO_ROOT" archive --format=zip -o "$ARCHIVE" "$EXPECTED_COMMIT" || overall_rc=1

cat > "${TEMP_ROOT}/extract_zip.py" <<'PY'
import pathlib, sys, zipfile
archive = pathlib.Path(sys.argv[1])
dest = pathlib.Path(sys.argv[2]).resolve()
with zipfile.ZipFile(archive) as zf:
    for info in zf.infolist():
        target = (dest / info.filename).resolve()
        if target != dest and dest not in target.parents:
            raise SystemExit("archive path escapes extraction directory: " + info.filename)
        if info.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, target.open("wb") as dst:
                dst.write(src.read())
print("EXTRACTED_COMMIT_SOURCE=" + str(dest))
PY
if (( overall_rc == 0 )); then
  run_logged 'extract-commit-archive' "$TEMP_ROOT" "$PYTHON_EXE" "${TEMP_ROOT}/extract_zip.py" "$ARCHIVE" "$SOURCE_ROOT" || overall_rc=1
fi

if (( overall_rc == 0 )); then
  [[ -f "${SOURCE_ROOT}/pyproject.toml" ]] || { echo "BLOCKED: exported root pyproject.toml missing."; overall_rc=1; }
  [[ -d "${SOURCE_ROOT}/tests" ]] || { echo "BLOCKED: exported root tests directory missing."; overall_rc=1; }
  [[ -d "${SOURCE_ROOT}/${ROUTER_TESTS_PATH}" ]] || { echo "BLOCKED: exported router test directory missing."; overall_rc=1; }
fi

if (( overall_rc == 0 )); then
  run_logged 'create-build-venv' "$TEMP_ROOT" "$PYTHON_EXE" -m venv "$BUILD_VENV" || overall_rc=1
fi
BUILD_PYTHON="${BUILD_VENV}/bin/python"
if (( overall_rc == 0 )); then
  run_logged 'install-pinned-build-tools' "$TEMP_ROOT" "$BUILD_PYTHON" -m pip install --disable-pip-version-check \
    "pip==${PINNED_PIP}" "build==${PINNED_BUILD}" "setuptools==${PINNED_SETUPTOOLS}" \
    "wheel==${PINNED_WHEEL}" "packaging==${PINNED_PACKAGING}" "pyproject-hooks==${PINNED_PYPROJECT_HOOKS}" || overall_rc=1
fi
if (( overall_rc == 0 )); then
  run_logged 'download-pinned-pytest-wheelhouse' "$TEMP_ROOT" "$BUILD_PYTHON" -m pip download --only-binary=:all: \
    --disable-pip-version-check --dest "$WHEELHOUSE" "pytest==${PINNED_PYTEST}" || overall_rc=1
fi
if (( overall_rc == 0 )); then
  run_logged 'build-application-wheel' "$SOURCE_ROOT" "$BUILD_PYTHON" -m build --wheel --no-isolation --outdir "$DIST" "$SOURCE_ROOT" || overall_rc=1
fi

APP_WHEEL=""
WHEEL_HASH=""
if (( overall_rc == 0 )); then
  mapfile -t wheel_files < <(find "$DIST" -maxdepth 1 -type f -name '*.whl' -print)
  if (( ${#wheel_files[@]} != 1 )); then
    echo "BLOCKED: expected exactly one built wheel; found ${#wheel_files[@]}"; overall_rc=1
  else
    APP_WHEEL="${wheel_files[0]}"
    WHEEL_HASH="$(sha256sum "$APP_WHEEL" | awk '{print $1}')"
    echo "APPLICATION_WHEEL=$APP_WHEEL"
    echo "APPLICATION_WHEEL_SHA256=$WHEEL_HASH"
  fi
fi

if (( overall_rc == 0 )); then
  run_logged 'create-test-venv' "$TEMP_ROOT" "$PYTHON_EXE" -m venv "$TEST_VENV" || overall_rc=1
fi
TEST_PYTHON="${TEST_VENV}/bin/python"
if (( overall_rc == 0 )); then
  run_logged 'install-pytest-offline' "$TEMP_ROOT" "$TEST_PYTHON" -m pip install --no-index \
    --find-links "$WHEELHOUSE" "pytest==${PINNED_PYTEST}" || overall_rc=1
fi
if (( overall_rc == 0 )); then
  run_logged 'install-commit-wheel-offline' "$TEMP_ROOT" "$TEST_PYTHON" -m pip install \
    --no-index --no-deps "$APP_WHEEL" || overall_rc=1
fi

if (( overall_rc == 0 )); then
  cat > "$PYTEST_CONFIG" <<'INI'
[pytest]
addopts = -ra
INI
  export PYTHONPATH=""
  export PYTHONNOUSERSITE=1
  export PYTHONDONTWRITEBYTECODE=1
  export PIP_NO_INDEX=1

  cat > "${TEMP_ROOT}/verify_installed.py" <<'PY'
import pathlib, sys, axiompr1me
module = pathlib.Path(axiompr1me.__file__).resolve()
prefix = pathlib.Path(sys.prefix).resolve()
if prefix not in module.parents:
    raise SystemExit("package did not import from the clean test environment: " + str(module))
print("INSTALLED_PACKAGE=" + str(module))
print("VENV_PREFIX=" + str(prefix))
print("PACKAGE_VERSION=" + axiompr1me.__version__)
PY
  run_logged 'installed-package-import-check' "$SOURCE_ROOT" "$TEST_PYTHON" "${TEMP_ROOT}/verify_installed.py" || overall_rc=1
  if (( overall_rc == 0 )); then
    run_logged 'installed-module-cli-version' "$SOURCE_ROOT" "$TEST_PYTHON" -m axiompr1me version || overall_rc=1
  fi
  if (( overall_rc == 0 )); then
    [[ -x "${TEST_VENV}/bin/axiompr1me" ]] || { echo 'BLOCKED: installed axiompr1me console script missing.'; overall_rc=1; }
    if (( overall_rc == 0 )); then
      run_logged 'installed-console-cli-version' "$SOURCE_ROOT" "${TEST_VENV}/bin/axiompr1me" version || overall_rc=1
    fi
  fi
  if (( overall_rc == 0 )); then
    run_pytest_suite 'phase1-installed-package' 'tests' "$SOURCE_ROOT" "$TEST_PYTHON" "$PYTEST_CONFIG" || overall_rc=1
  fi
  if (( overall_rc == 0 )); then
    run_pytest_suite 'router-installed-package' "$ROUTER_TESTS_PATH" "$SOURCE_ROOT" "$TEST_PYTHON" "$PYTEST_CONFIG" || overall_rc=1
  fi
  if (( overall_rc == 0 )); then
    if [[ -d "${SOURCE_ROOT}/${MENU_TESTS_PATH}" ]]; then
      run_pytest_suite 'menu-installed-package' "$MENU_TESTS_PATH" "$SOURCE_ROOT" "$TEST_PYTHON" "$PYTEST_CONFIG" || overall_rc=1
    else
      echo "MENU_SUITE=NOT_TESTED (directory absent in this commit: $MENU_TESTS_PATH)"
    fi
  fi
fi

SUMMARY_LOG="${LOG_DIR}/summary_$(log_stamp)_$$.log"
{
  printf 'EXPECTED_COMMIT=%s\nVERIFIED_HEAD=%s\nPYTHON_VERSION=%s\n' "$EXPECTED_COMMIT" "$actual_head" "$python_version"
  printf 'APPLICATION_WHEEL=%s\nAPPLICATION_WHEEL_SHA256=%s\n' "$APP_WHEEL" "$WHEEL_HASH"
  printf 'PHASE2=NOT_TESTED\nMENU_SUITE=NOT_TESTED_IF_ABSENT\n--- RUN RECORDS ---\n'
  printf '%s\n' "${RUN_RECORDS[@]}"
  printf 'OVERALL=%s\n' "$([[ $overall_rc -eq 0 ]] && echo PASS || echo FAIL_OR_BLOCKED)"
} | tee "$SUMMARY_LOG"
SUMMARY_HASH="$(sha256sum "$SUMMARY_LOG" | awk '{print $1}')"
echo "SUMMARY_LOG=$SUMMARY_LOG"
echo "SUMMARY_LOG_SHA256=$SUMMARY_HASH"

if (( overall_rc == 0 )); then
  echo 'OVERALL=PASS (all mandatory suites and installed-package checks completed; Phase 2 remains NOT_TESTED).'
  exit 0
fi
echo 'OVERALL=FAIL_OR_BLOCKED'
exit 1