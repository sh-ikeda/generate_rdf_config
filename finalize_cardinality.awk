BEGIN {
    OFS = "\t"
}

FNR==1 {
    print
    next
}

FNR>=2 {
    for (i=2;i<=NF;i++) {
        if (!$i) {
            a[" "] = 1
        } else {
            a[$i] = 1
        }
    }
    if (a["*;"]) {
        c = "*;"
    } else if (a["+;"]) {
        if (a[" "]||a["?;"]) {
            c = "*;"
        } else {
            c = "+;"
        }
    } else if (a["?;"]) {
        c = "?;"
    } else if (a[" "]) {
        c = "?;"
    } else {
        c = ";"
    }
    print $0 "\t" c
    delete a
}