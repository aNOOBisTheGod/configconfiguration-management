echo "Testing Stage 5 - mkdir and touch commands"
vfs-info
ls
mkdir newdir
mkdir /absolute/path
touch newfile.txt
touch /absolute/file.txt
ls
cd newdir
ls
touch file_in_newdir.txt
ls
cd /
ls
echo "Testing error handling"
mkdir
touch
echo "Stage 5 testing complete"
exit
