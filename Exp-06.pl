% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 1

% Experiment 6: Travel Route Recommendation
% Query: route(bhopal,delhi).

road(bhopal,indore).
road(indore,ujjain).
road(ujjain,delhi).
road(bhopal,sagar).
road(sagar,jabalpur).

route(X,Y) :- road(X,Y).
route(X,Y) :- road(X,Z), route(Z,Y).
