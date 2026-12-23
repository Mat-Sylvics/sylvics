# Moving around and handling files from the terminal, on Mac and Linux.
# On Windows, use the same lines in Git Bash or WSL.
exit 0   # A cheat sheet, not a script: running it stops here. Copy single lines instead.

pwd                     # where am I
ls -la                  # what is here, hidden files included
cd FOLDER               # go into a folder;  cd ..  goes up;  cd ~  goes home
mkdir -p a/b/c          # make folders, parents included

cp FILE COPY            # copy;  cp -r FOLDER COPY  for a folder
mv OLD NEW              # move or rename
rm FILE                 # delete, with no bin. Check twice. rm -r FOLDER deletes a folder

cat FILE                # print a file;  less FILE  to scroll it (q quits)
head -20 FILE           # first 20 lines;  tail -f FILE  follows a growing log
grep -rn "WORD" .       # find a word in every file below here, with line numbers
find . -name "*.pdf"    # find files by name

du -sh *                # how big is each thing here
open .                  # Mac: open this folder in Finder (Linux: xdg-open .)

# Keys: Tab completes a name, Up arrow brings back the last command, Ctrl+C stops what is running,
# Ctrl+R searches past commands.
