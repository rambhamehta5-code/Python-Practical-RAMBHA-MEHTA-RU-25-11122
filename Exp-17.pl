% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 3

% Experiment 17: Legal Eligibility Checker
% Queries: eligible(rahul,vote). eligible(amit,drive).

age(rahul,20).
age(amit,17).
age(riya,25).

eligible(Person,vote) :- age(Person,A), A >= 18.
eligible(Person,drive) :- age(Person,A), A >= 18.
eligible(Person,employment) :- age(Person,A), A >= 18.
