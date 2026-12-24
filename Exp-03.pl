% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 1

% Experiment 3: List Operations
% Queries: append_list([1,2],[3,4],R). reverse_list([1,2,3],R).
% member_search(2,[1,2,3]). list_length([1,2,3],N).

append_list([], L, L).
append_list([H|T], L, [H|R]) :- append_list(T,L,R).

reverse_list([], []).
reverse_list([H|T], R) :- reverse_list(T,X), append_list(X,[H],R).

member_search(X,[X|_]).
member_search(X,[_|T]) :- member_search(X,T).

list_length([],0).
list_length([_|T],N) :- list_length(T,M), N is M+1.
