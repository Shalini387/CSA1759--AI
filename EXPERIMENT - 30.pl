goal(c).

rule(c) :- rule(b).
rule(b) :- fact(a).

fact(a).
