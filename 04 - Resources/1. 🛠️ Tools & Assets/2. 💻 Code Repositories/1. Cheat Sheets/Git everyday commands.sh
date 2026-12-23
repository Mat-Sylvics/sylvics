# The twenty git commands that cover most days, in the order you meet them.
# Copy one line at a time. Words in CAPITALS are yours to replace.
exit 0   # A cheat sheet, not a script: running it stops here. Copy single lines instead.

# Start
git init                          # make this folder a repository
git clone URL                     # copy a repository from the web
git status                        # what changed, what is staged; run it often

# Save work
git add FILE                      # stage one file
git add -p                        # stage piece by piece, reading each change
git commit -m "Say what and why"  # save the staged changes
git commit --amend                # fix the last commit's message or add a forgotten file (before pushing)

# Look back
git log --oneline --graph         # history, one line per commit
git diff                          # changes not staged yet
git diff --staged                 # changes about to be committed
git show COMMIT                   # one commit in full

# Branches
git switch -c NAME                # new branch, and move to it
git switch main                   # back to main
git merge NAME                    # bring a branch into the current one

# Share
git pull                          # fetch and merge what others pushed
git push -u origin NAME           # first push of a new branch
git push                          # every push after that

# Undo, safely
git restore FILE                  # throw away unstaged changes to a file
git restore --staged FILE         # unstage, keep the change
git revert COMMIT                 # a new commit that undoes an old one (safe on shared branches)
git stash / git stash pop         # put changes aside, take them back
