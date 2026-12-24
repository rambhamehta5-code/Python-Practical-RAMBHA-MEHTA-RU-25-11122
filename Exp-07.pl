% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 2

% Experiment 7: Breadth First Search (BFS)
% Query: bfs(a,g,Path).

edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(f,g).

bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).
bfs_queue([Path|Queue], Goal, Result) :-
    Path = [Node|_],
    findall([Next|Path],
            (edge(Node,Next), \\+ member(Next,Path)),
            NewPaths),
    append(Queue,NewPaths,NewQueue),
    bfs_queue(NewQueue,Goal,Result).
