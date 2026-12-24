% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 3

% Experiment 16: Semantic Network and Inference
% Queries: inferred_fact(robin,can_fly). inferred_fact(robin,has_wings).

is_a(robin,bird).
is_a(tweety,bird).
property(bird,has_wings).
property(bird,can_fly).

inferred_fact(X,Property) :-
    is_a(X,Class),
    property(Class,Property).
