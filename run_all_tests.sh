for folder in "$@"
do
	echo "== $folder =="
	pytest -q "$folder"
done
