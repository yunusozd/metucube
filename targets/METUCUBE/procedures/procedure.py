# Script Runner test script
cmd("METUCUBE EXAMPLE")
wait_check("METUCUBE STATUS BOOL == 'FALSE'", 5)
