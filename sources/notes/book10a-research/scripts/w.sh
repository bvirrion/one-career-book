W () 
{ 
    grep -v '^ *$' dl/x/$1/f.txt | tr '\n' ' ' | sed 's/[ |]\+/ /g' | cut -c${2:-1}-${3:-2500};
    echo
}
