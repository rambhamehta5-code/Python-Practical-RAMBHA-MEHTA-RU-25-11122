% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 2

% Experiment 10: Rule-Based Fault Diagnosis (Car)
% Queries: diagnose(car1,R). diagnose(car2,R).

symptom(car1, engine_not_starting).
symptom(car1, lights_dim).
symptom(car2, engine_overheating).
symptom(car3, battery_ok).
symptom(car3, engine_not_starting).

diagnose(Car, weak_battery) :-
    symptom(Car,engine_not_starting),
    symptom(Car,lights_dim).
diagnose(Car, cooling_system_problem) :-
    symptom(Car,engine_overheating).
diagnose(Car, starter_or_fuel_problem) :-
    symptom(Car,engine_not_starting),
    symptom(Car,battery_ok).
