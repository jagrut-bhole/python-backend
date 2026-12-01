
# 🐧 Git Bash & Linux Commands Cheat Sheet

> A practical reference guide for Git Bash and Linux commands used in everyday development.

---

## 📑 Table of Contents

1. [File Reading Commands](#1-file-reading-commands)
2. [File Editing Commands](#2-file-editing-commands)
3. [Directory Navigation](#3-directory-navigation-commands)
4. [File and Folder Creation](#4-file-and-folder-creation-commands)
5. [File and Folder Deletion](#5-file-and-folder-deletion-commands)
6. [Search Commands](#6-search-commands)
7. [Specific Line Commands](#7-file-context-and-specific-line-commands)
8. [Git Commands](#8-git-commands)
9. [File Management](#9-additional-file-management-commands)
10. [Development Commands](#10-useful-development-commands)

---

## 1. File Reading Commands

| Command | Usage | Example |
|:---|:---|:---|
| `cat` | Read complete file | `cat app.py` |
| `less` | Read file page by page | `less app.py` |
| `more` | Read file page by page | `more app.py` |
| `head` | Show first 10 lines | `head app.py` |
| `tail` | Show last 10 lines | `tail app.py` |
| `nl` | Show line numbers | `nl -ba app.py` |
| `tac` | Read file in reverse | `tac app.py` |
| `wc` | Count lines, words, characters | `wc -l app.py` |
| `file` | Check file type | `file app.py` |

### Examples

```bash
cat app.py
less app.py
head -n 20 app.py
tail -n 20 app.py
nl -ba app.py
wc -l app.py
```

---

## 2. File Editing Commands

| Command | Usage | Example |
|:---|:---|:---|
| `nano` | Edit file in terminal | `nano app.py` |
| `vim` | Edit file using Vim | `vim app.py` |
| `vi` | Open Vi editor | `vi app.py` |
| `code` | Open file in VS Code | `code app.py` |
| `echo` | Write text to file | `echo "Hello" > app.txt` |
| `printf` | Write formatted text | `printf "Hello\nWorld\n" > app.txt` |
| `sed` | Replace text in file | `sed -i 's/old/new/g' app.py` |

### Nano Shortcuts

| Shortcut | Usage |
|:---|:---|
| `CTRL + O` | Save file |
| `Enter` | Confirm filename |
| `CTRL + X` | Exit editor |
| `CTRL + W` | Search text |
| `CTRL + K` | Cut current line |
| `CTRL + U` | Paste cut text |

### Vim Shortcuts

| Shortcut | Usage |
|:---|:---|
| `i` | Enter insert mode |
| `Esc` | Exit insert mode |
| `:w` | Save file |
| `:q` | Exit editor |
| `:wq` | Save and exit |
| `:q!` | Exit without saving |
| `dd` | Delete current line |
| `yy` | Copy current line |
| `p` | Paste copied text |
| `/keyword` | Search keyword |

---

## 3. Directory Navigation Commands

| Command | Usage | Example |
|:---|:---|:---|
| `pwd` | Show current directory | `pwd` |
| `ls` | List files and folders | `ls` |
| `ls -l` | Detailed file listing | `ls -l` |
| `ls -la` | Show hidden files | `ls -la` |
| `cd` | Change directory | `cd project` |
| `cd ..` | Go back one directory | `cd ..` |
| `cd ~` | Go to home directory | `cd ~` |
| `cd -` | Go to previous directory | `cd -` |
| `tree` | Show directory structure | `tree` |

### Examples

```bash
pwd
ls
ls -la
cd project
cd ..
cd ~
cd -
tree
```

---

## 4. File and Folder Creation Commands

| Command | Usage | Example |
|:---|:---|:---|
| `touch` | Create empty file | `touch app.py` |
| `mkdir` | Create folder | `mkdir project` |
| `mkdir -p` | Create nested folders | `mkdir -p src/components` |
| `cp` | Copy file | `cp app.py backup.py` |
| `mv` | Move or rename file | `mv old.py new.py` |
| `rmdir` | Delete empty folder | `rmdir test` |

### Examples

```bash
touch app.py
mkdir project
mkdir -p src/components
cp app.py backup.py
mv old.py new.py
rmdir test
```

---

## 5. File and Folder Deletion Commands

| Command | Usage | Example |
|:---|:---|:---|
| `rm` | Delete file | `rm app.py` |
| `rm -i` | Delete with confirmation | `rm -i app.py` |
| `rm -r` | Delete folder recursively | `rm -r test` |
| `rm -rf` | Force-delete recursively | `rm -rf test` |

> ⚠️ **Warning:** `rm -rf` can permanently delete files and folders without confirmation. Always verify the target path before running it.

---

## 6. Search Commands

| Command | Usage | Example |
|:---|:---|:---|
| `grep` | Search text in file | `grep "hello" app.py` |
| `grep -i` | Case-insensitive search | `grep -i "hello" app.py` |
| `grep -n` | Show matching line numbers | `grep -n "login" app.py` |
| `grep -r` | Search recursively | `grep -rn "login" src/` |
| `find` | Find files and folders | `find . -name "*.py"` |
| `which` | Find executable location | `which python` |

### Examples

```bash
grep "hello" app.py
grep -i "hello" app.py
grep -n "login" app.py
grep -rn "login" src/
find . -name "*.py"
find . -type d
which python
```

---

## 7. File Context and Specific Line Commands

| Command | Usage | Example |
|:---|:---|:---|
| `sed -n` | Display specific lines | `sed -n '10,30p' app.py` |
| `awk` | Display specific line range | `awk 'NR>=10 && NR<=30' app.py` |
| `grep -A` | Show lines after match | `grep -A 5 "login" app.py` |
| `grep -B` | Show lines before match | `grep -B 5 "login" app.py` |
| `grep -C` | Show surrounding context | `grep -C 5 "login" app.py` |

### Examples

```bash
# Display lines 10 to 30
sed -n '10,30p' app.py

# Display lines 20 to 50
awk 'NR>=20 && NR<=50' app.py

# Show 5 lines after match
grep -A 5 "login" app.py

# Show 5 lines before match
grep -B 5 "login" app.py

# Show surrounding context
grep -C 5 "login" app.py
```

---

## 8. Git Commands

| Command | Usage | Example |
|:---|:---|:---|
| `git status` | Check working tree status | `git status` |
| `git log` | View commit history | `git log` |
| `git log --oneline` | Compact commit history | `git log --oneline` |
| `git diff` | View file changes | `git diff` |
| `git diff --staged` | View staged changes | `git diff --staged` |
| `git add` | Stage changes | `git add app.py` |
| `git commit` | Commit changes | `git commit -m "Updated app"` |
| `git branch` | List branches | `git branch` |
| `git checkout` | Switch branches | `git checkout main` |
| `git switch` | Switch branches | `git switch main` |
| `git pull` | Pull remote changes | `git pull` |
| `git push` | Push local commits | `git push` |
| `git stash` | Temporarily save changes | `git stash` |

### Common Git Workflow

```bash
# Check working tree
git status

# Stage all changes
git add .

# Commit changes
git commit -m "Added new feature"

# Push changes
git push
```

### More Git Commands

```bash
# View commit history
git log --oneline

# View changes
git diff

# Create a new branch
git switch -c feature-branch

# Switch to main branch
git switch main

# Save changes temporarily
git stash

# Restore saved changes
git stash pop
```

---

## 9. Additional File Management Commands

| Command | Usage | Example |
|:---|:---|:---|
| `sort` | Sort file contents | `sort names.txt` |
| `uniq` | Remove adjacent duplicates | `sort names.txt \| uniq` |
| `diff` | Compare two files | `diff old.py new.py` |
| `cut` | Extract columns | `cut -d',' -f1 data.csv` |
| `tr` | Transform characters | `echo "hello" \| tr 'a-z' 'A-Z'` |
| `tee` | Display and save output | `ls \| tee files.txt` |
| `xargs` | Pass input to another command | `cat files.txt \| xargs ls -l` |

### Examples

```bash
# Sort names
sort names.txt

# Remove duplicate lines
sort names.txt | uniq

# Compare two files
diff old.py new.py

# Extract first column
cut -d',' -f1 data.csv

# Convert lowercase to uppercase
echo "hello" | tr 'a-z' 'A-Z'

# Display and save output
ls -la | tee files.txt
```

---

## 10. Useful Development Commands

| Requirement | Command |
|:---|:---|
| Show current location | `pwd` |
| List all files | `ls -la` |
| Read complete file | `cat filename` |
| Read large file | `less filename` |
| Show first 50 lines | `head -n 50 filename` |
| Show last 50 lines | `tail -n 50 filename` |
| Read lines 20–50 | `sed -n '20,50p' filename` |
| Read with line numbers | `nl -ba filename` |
| Search for a function | `grep -n "function_name" filename` |
| Search entire project | `grep -rn "keyword" .` |
| Find JavaScript files | `find . -name "*.js"` |
| Find Python files | `find . -name "*.py"` |
| Edit a file | `nano filename` |
| Open in VS Code | `code filename` |
| Compare files | `diff file1 file2` |
| Check Git changes | `git diff` |
| Open current project | `code .` |

---

## ⭐ Bonus: Important Terminal Tips

### 1. Command Chaining

| Operator | Usage | Example |
|:---|:---|:---|
| `&&` | Run next command if previous succeeds | `mkdir app && cd app` |
| `\|\|` | Run next command if previous fails | `cd app \|\| mkdir app` |
| `;` | Run commands sequentially | `pwd; ls; date` |
| `\|` | Pass output to another command | `ls \| grep ".py"` |

### 2. Output Redirection

| Operator | Usage | Example |
|:---|:---|:---|
| `>` | Write and overwrite file | `echo "Hello" > file.txt` |
| `>>` | Append to file | `echo "World" >> file.txt` |
| `<` | Read input from file | `sort < names.txt` |
| `2>` | Redirect error output | `command 2> error.log` |
| `2>&1` | Redirect errors to standard output | `command > output.log 2>&1` |

### 3. Terminal Keyboard Shortcuts

| Shortcut | Usage |
|:---|:---|
| `CTRL + C` | Stop current command |
| `CTRL + L` | Clear terminal screen |
| `CTRL + D` | Exit shell or send EOF |
| `CTRL + A` | Move cursor to beginning |
| `CTRL + E` | Move cursor to end |
| `CTRL + R` | Search command history |
| `TAB` | Auto-complete commands and paths |
| `↑ / ↓` | Navigate command history |

---

## 📌 Important Notes

- Git Bash supports many common Linux commands on Windows.
- Some commands and options behave differently between Linux and Git Bash.
- `tree` may need to be installed separately.
- `code` requires VS Code to be available in PATH.
- Be careful when using destructive commands such as `rm -rf`.
- Use `man command` on Linux to read manual pages.
- Use `command --help` to see available options.

---

## 🚀 Happy Coding!

**Keep practicing Git Bash and Linux commands to become more efficient in development.**
