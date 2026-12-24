% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 3

% Experiment 15: Resolution and Unification
% Query: mortal(socrates).
% Knowledge: human(socrates), and all humans are mortal.

human(socrates).
mortal(X) :- human(X).

% Resolution: human(socrates) and (human(X) -> mortal(X))
% Unification: X = socrates. Therefore mortal(socrates) is true.
