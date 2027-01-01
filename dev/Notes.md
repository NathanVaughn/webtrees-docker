# Notes

## Update Checks

The image disables upstream update checks using `docker/disable-updates.py`.

## PHP Versions

<https://webtrees.net/download>

Also see <https://www.php.net/archive/2026.php#2026-10-21-5>

## Release Dates

<https://api.github.com/repos/fisharebest/webtrees/releases?per_page=20>

## Building Image

Example:

```powershell
uv run .\dev\baker.py --file --version 2.2.4
docker buildx bake webtrees
```
