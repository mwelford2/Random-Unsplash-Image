# Random Unsplash Image Downloader
This is a simple python project that uses the Unsplash API to download a random image according to the parameters Unsplash allows, described below:

| Parameter        | Description |
| ---------------- | ----------- |
| `collections`    | Public collection ID(s) to filter selection. Multiple IDs must be comma-separated. |
| `topics`         | Public topic ID(s) to filter selection. Multiple IDs must be comma-separated. |
| `username`       | Limit selection to a single user. |
| `query`          | Limit selection to photos matching a search term. |
| `orientation`    | Filter by photo orientation. Valid values: `landscape`, `portrait`, `squarish`. |
| `content_filter` | Limit results by [content safety](https://unsplash.com/documentation#content-safety). Default: `low`. Valid values: `low`, `high`. |
| `count`          | Number of photos to return. Default: `1`. Maximum: `30`. |

## Usage
To use this project, first clone the repo:
```bash
git clone https://github.com/mwelford2/Random-Unsplash-Image.git
```
After that, make sure your Unsplash API key (free to make, with rate limits) is set as an environment variable:
```bash
export UNSPLASH_ACCESS_KEY=<ENTER YOUR UNSPLASH ACCESS KEY HERE>
```
Then, a python virtual environment must be created within the project directory:
```bash
cd Random-Unsplash-Image/
python -m venv .venv
source .venv/bin/activate
```
Then, install the dependencies:
```bash
pip install -r requirements.txt
```

Thats it! to run it just run
```bash
python unsplash_random_image.py
```
with the venv still activated and follow the instructions!

> **Note:** The UNSPLASH_ACCESS_KEY environment variable must be set every time a new terminal instance is created. To remedy this, you can either alter your ~/.zshrc (or equivalent) to set this variable on every new terminal session, or hardcode the access key into the python file (by replacing `os.environ[UNSPLASH_ACCESS_KEY]` with your key), though the latter is not recommended. These are certainly not the *only* solutions just some ideas.
