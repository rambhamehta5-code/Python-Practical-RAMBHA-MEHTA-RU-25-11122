% Name: Rambha Mehta
% ERP No.: 11122
% Unit No.: 1

% Experiment 4: College Timetable Database
% Queries: teaches(rahul,S). room(java,monday,R). faculty_subject(amit,S).

faculty(rahul, java).
faculty(amit, python).
faculty(neha, ai).

timetable(java, monday, room101).
timetable(python, tuesday, room102).
timetable(ai, wednesday, room103).

teaches(Faculty, Subject) :- faculty(Faculty, Subject).
room(Subject, Day, Room) :- timetable(Subject, Day, Room).
faculty_subject(Faculty, Subject) :- faculty(Faculty, Subject).
