dob(john,date(1990,5,1)).
dob(jane,date(1985,12,10)).
dob(mike,date(1978,2,28)).
dob(sue,date(1995,8,15)).
dob(lucas,date(2000,4,22)).
persondetails(Name,DOB) :-
    dob(Name,DOB).

