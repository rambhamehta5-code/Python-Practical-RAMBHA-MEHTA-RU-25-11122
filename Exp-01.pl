% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 1

% Experiment 1: Student-Course Knowledge Base
% Queries: student(rahul). enrolled(rahul,java). studies(amit, X).

student(rahul).
student(amit).
student(riya).

course(java).
course(python).
course(ai).

enrolled(rahul, java).
enrolled(amit, python).
enrolled(riya, ai).

studies(Student, Course) :- enrolled(Student, Course).
