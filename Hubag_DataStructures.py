students = [
    
    "Philippe" , "Elijah" , "Anikka" , "Sabriyyah" , "Janessa"
    
    ]
    
phil = students[0]
elijah = students[1]
anikka = students[2]
sabriyyah = students[3]
janessa = students[4]


phil = ( "Philippe" , 15 , "Grade 10" , "Graviton" )
elijah = ( "Elijah" , 15 , "Grade 10" , "Electron" )
anikka = ( "Anikka" , 15 , "Grade 10" , "Electron" )
sabriyyah = ( "Sabriyyah" , 15 , "Grade 10" , "Tau" )
janessa = ( "Janessa" , 15 , "Grade 10" , "Graviton" )

print ( anikka[0], anikka[2], anikka[3] )

grades = {
    
    "phil" : "Grade: 99" ,
    "elijah" : "Grade: 96" ,
    "anikka" : "Grade: 98" ,
    "sabriyyah" : "Grade: 95" ,
    "janessa" : "Grade: 96" 
    
}

print ( grades["phil"] )

grades["phil"] = "Grade: 90"
print ( grades["phil"] )

grades["dwayne"] = "Grade: 100"
print ( grades["dwayne"] )
