{
  echo "=== TREE ==="
  git ls-files '*.py'
  echo ""
  for f in $(git ls-files '*.py'); do
    echo "=== $f ==="
    cat "$f"
    echo ""
  done
} > bundle.txt
