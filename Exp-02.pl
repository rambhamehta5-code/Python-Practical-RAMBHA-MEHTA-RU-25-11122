% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 1

% Experiment 2: Arithmetic, Factorial and Fibonacci
% Queries: add(10,5,R). fact(5,F). fib(6,F).

add(A,B,R) :- R is A+B.
subtract_num(A,B,R) :- R is A-B.
multiply(A,B,R) :- R is A*B.
divide_num(A,B,R) :- B =\= 0, R is A/B.

fact(0,1).
fact(N,F) :- N > 0, N1 is N-1, fact(N1,F1), F is N*F1.

fib(0,0).
fib(1,1).
fib(N,F) :- N > 1, N1 is N-1, N2 is N-2,
            fib(N1,F1), fib(N2,F2), F is F1+F2.
