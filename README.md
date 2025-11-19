# crispresso_docs
Documentation website for CRISPResso.


First make sure your conda environment has `mdbook` installed,then to add another version do the following:
1. Create a new version directory (i.e. v2.4.2)
2. Run `bash ./check_files.sh` to copy tool folder and files and update dropdowns
3. Run `python generate.py` to create usage and parameter files
4. Change directories to your new version with `cd`
5. Run `mdbook init --theme` to create your version book files
6. Return to the parent directory with `cd ..`
7. Run `make serve` to generate the books and serve on `localhost:3000`
8. Make sure everything is copied over correctly and make any necessary version specific changes.