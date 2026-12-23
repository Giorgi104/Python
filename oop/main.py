''''Football Team Managmenet System

შექმენით კლასი FootballTeam.
ინსტანსს უნდა გააჩნდეს შემდეგი ატრიბუტები:
team_name (string) - კლუბის სახელი
coach (string) - მწვრთნელი
players - მოთამაშეების სია(შექმნისას ცარიელი უნდა იყოს)

კლასს უნდა გააჩნდეს შემდეგი მეთოდები:
1. მოთამაშის დამატება - მოთამაშის სახელი, პოზიცია, სათამაშო ნომერი, 
   ასაკი და ეროვნება(დიქტის სახით უნდა დაემატოს მოთამაშეების სიაში)

2. მოთამაშის წაშლა - მოთამაშე უნდა წაიშალოს სიიდან სათამაშო ნომრის მიხედვით

3. მოთამაშის ინფორმაციის განახლება - მოთამაშე უნდა მონახოთ სათამაშო ნომრის მიხედვით
   და უნდა დაუსეტოთ ისეთი ინფორმაცია, რომელსაც გადასცემთ ამ მეთოდს, მაგ: "goal": 1 
   ანუ key და value უნდა იყოს გადაცემული ამავე მეთოდის გამოძახებისას!

4. კლუბის ინფორმაციის ჩვენება - გამოიტანეთ კლუბის სახელი, მწვრთნელის სახელი და მოთამაშეების სია

5. მოთამაშის ინფორმაციის ჩვენება - უნდა გამოიტანოთ ინფორმაცია მოთამაშის ნომრის მიხედვით
'''''
from oop.Football import FootballTeam

dinamo = FootballTeam('dinamo','temur qedzbaia')
print(dinamo.coach)
print(dinamo.team_name)

dinamo.add_player('ronaldo','cf',7,44,'portugal')
print(dinamo.club_information())
dinamo.goal_update(7,34)
print(dinamo.player_info(7))
dinamo.delete_player(7)
print(dinamo.club_information())











