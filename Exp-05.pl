% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 1

% Experiment 5: Student Performance Classification
% Queries: result(rahul,R). result(amit,R). result(riya,R).

marks(rahul,90).
marks(amit,65).
marks(riya,30).
marks(neha,85).

result(S,topper) :- marks(S,M), M >= 80.
result(S,average) :- marks(S,M), M >= 40, M < 80.
result(S,fail) :- marks(S,M), M < 40.
