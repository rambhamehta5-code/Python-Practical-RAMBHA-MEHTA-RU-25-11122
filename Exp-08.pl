% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 2

% Experiment 8: Depth First Search (DFS)
% Query: dfs(a,g,Path).

edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(f,g).

dfs(Start,Goal,Path) :- dfs_path(Start,Goal,[Start],Rev), reverse(Rev,Path).

dfs_path(Goal,Goal,Visited,Visited).
dfs_path(Node,Goal,Visited,Path) :-
    edge(Node,Next),
    \\+ member(Next,Visited),
    dfs_path(Next,Goal,[Next|Visited],Path).
