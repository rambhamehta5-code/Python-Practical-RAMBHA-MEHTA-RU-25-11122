% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 3

% Experiment 14: University Course Advisory System
% Query: recommend(rahul,Course).

interest(rahul, artificial_intelligence).
interest(amit, web_development).
interest(riya, data_science).

elective(artificial_intelligence, machine_learning).
elective(artificial_intelligence, robotics).
elective(web_development, full_stack_development).
elective(data_science, data_mining).

recommend(Student,Course) :-
    interest(Student,Area),
    elective(Area,Course).
