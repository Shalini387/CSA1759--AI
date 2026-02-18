match([], _).
match([H|T], [H|T2]) :-
    match(T, T2).
