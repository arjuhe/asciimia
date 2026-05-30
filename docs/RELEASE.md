# Release Guide for asciimia

This document outlines the release process for asciimia, including version management, PyPI publication, and testing procedures.

## Release Process

### Prerequisites
- Ensure all tests pass: `pytest`
- Code style compliance: `black` and `flake8`
- All changes committed and pushed to main branch
- Update CHANGELOG.md with new features and fixes

### Step 1: Update Version Number

Update `version` in `setup.py`:

```python
setup(
    name="asciimia",
    version="X.Y.Z",  # Update this following semantic versioning
    ...
)
```

Follow [Semantic Versioning](https://semver.org/):
- **MAJOR.MINOR.PATCH** (e.g., 0.1.0)
- MAJOR: Breaking API changes
- MINOR: New features (backward compatible)
- PATCH: Bug fixes only

### Step 2: Update CHANGELOG.md

Add a new section for the release:

```markdown
## [X.Y.Z] - YYYY-MM-DD

### Added
- New features

### Changed
- Modified features

### Fixed
- Bug fixes

### Security
- Security updates
```

### Step 3: Create Git Tag

```bash
git tag -a vX.Y.Z -m "Release version X.Y.Z"
git push origin vX.Y.Z
```

### Step 4: Build Distribution Packages

```bash
# Install build tools
pip install build twine

# Build source and wheel distributions
python -m build
```

This creates:
- `dist/asciimia-X.Y.Z.tar.gz` (source distribution)
- `dist/asciimia-X.Y.Z-py3-none-any.whl` (wheel)

### Step 5: Verify Distributions

```bash
# Check package contents and metadata
twine check dist/*

# Optional: test locally
pip install dist/asciimia-X.Y.Z-py3-none-any.whl
asciimia --help
```

### Step 6: Publish to PyPI

```bash
# For production PyPI
twine upload dist/asciimia-X.Y.Z*

# For TestPyPI (recommended for testing)
twine upload --repository testpypi dist/asciimia-X.Y.Z*
```

You'll need PyPI credentials configured in `~/.pypirc`:

```ini
[distutils]
index-servers =
    pypi
    testpypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi-AgEIcHlwaS5vcmc...

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = pypi-AgEIcHlwaS5vcmc...
```

### Step 7: Verify Publication

```bash
# Check PyPI package page
# https://pypi.org/project/asciimia/

# Install from PyPI
pip install asciimia==X.Y.Z
```

## Local Testing Workflow

### Run Tests
```bash
pytest -v
```

### Check Code Quality
```bash
black --check asciimia/
flake8 asciimia/
```

### Manual Testing
```bash
# Test conversion with test image
asciimia convert test_image.png --width 80

# Test with custom characters
asciimia convert test_image.jpg --chars " .:-=+*#%@"

# Test colored output
asciimia convert test_image.png --color --color-depth xterm256

# Test shell completion
asciimia completion --shell bash
```

## Troubleshooting

### Build Issues
- Clear build artifacts: `rm -rf build dist *.egg-info`
- Rebuild: `python -m build`

### PyPI Upload Issues
- Verify credentials in `~/.pypirc`
- Check for invalid version format
- Ensure metadata in setup.py is complete

### Package Import Issues
- Verify `setup.py` entry points are correct
- Test installation in clean environment: `pip install -e .`

## Post-Release

1. **Announce Release**
   - Update project README
   - Post to relevant channels/communities
   - Update documentation sites

2. **Monitor Issues**
   - Watch for bug reports related to the release
   - Prepare hotfix if critical issues discovered

3. **Plan Next Release**
   - Create GitHub issues for next features
   - Update version in setup.py to next development version

## Version History

See [CHANGELOG.md](../CHANGELOG.md) for complete version history.
