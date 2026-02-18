parent(john, mary).
parent(john, tom).
parent(susan, mary).
parent(susan, tom).
parent(mary, anna).

male(john).
male(tom).
female(susan).
female(mary).
female(anna).

father(X, Y) :-
    parent(X, Y),
    male(X).

mother(X, Y) :-
    parent(X, Y),
    female(X).
