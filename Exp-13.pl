% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 3

% Experiment 13: Blocks World State Validation
% Queries: valid_stack(a,b). clear(a). valid_block(c).

on(a,b).
on(b,c).
on_table(c).
clear(a).

valid_stack(X,Y) :- on(X,Y).
valid_block(X) :- on_table(X).
valid_block(X) :- on(X,_).
