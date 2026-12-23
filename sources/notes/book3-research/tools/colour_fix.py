import re,sys
B='/home/bvirrion/repositories/one-course/one-career-book/parts/book3/careers/'
OPEN={ # first paragraph of "The job" (text before its ledger comment)
'butcher':"The butcher receives meat, cuts, trims and bones it, prepares the display counter and serves the customers.",
'fishmonger':"The fishmonger receives, prepares and sells fish and shellfish, and advises the customers.",
'cheesemaker':"The cheesemaker measures the milk, checks that it can make cheese, follows temperature and acidity at each step, and looks after the ripening.",
'catering-manager':"The catering manager organises the food service of a school, a hospital, a firm or a leisure centre: staff, purchases, menus, hygiene and budget.",
'kitchen-porter':"The kitchen porter supports the chefs: washing up, cleaning, unloading deliveries and simple preparation. With experience and training the job can lead to a post as trainee or junior chef, and employers can take on people without a diploma.",
'waiter':"The waiter receives the guests, answers questions on the menu, passes the orders to the kitchen, serves at the table and takes the payment.",
'barista':"The barista prepares coffee and other drinks and sets the machine: grind, dose, flow time, temperature and pressure. The rest is the work of a counter: customers, till, hot snacks, cakes, cleaning.",
'bartender':"The bartender is host and adviser of the guests at the bar: takes orders, prepares and serves drinks, takes payment, keeps the bar clean and stocked, and speaks to guests whose behaviour is out of order.",
'sommelier':"The sommelier selects, serves and advises on wine, from the taste of the guest and the dish. The job has two halves: the table, and the stock behind it.",
'restaurant-manager':"The restaurant manager answers for the kitchen and the waiting staff together: rotas, stock and budgets, suppliers, hygiene and licensing rules, recruitment and complaints.",
'hotel-receptionist':"The receptionist books, receives and registers the guests, plans the use of the rooms, posts the expenses and settles the bills.",
'hotel-housekeeper':"The housekeeper makes the rooms ready: beds, bathroom, floors, supplies and waste. Faults of the equipment are reported, and shared rooms are cleaned too.",
'concierge':"The concierge informs the guests about the town and arranges what they ask for: tables, tickets, journeys, flowers, errands and special requests. The work relies on a network of partners: chefs, ticket agents, drivers, florists, guides and other concierges.",
'hotel-manager':"The hotel manager leads the teams, sets room rates and budgets, follows the revenue, keeps the building in order and settles complaints.",
'tour-guide':"The guide describes places and answers questions, escorts the group, plans the route, and watches that rules and safety are kept.",
'mountain-guide':"The guide prepares the client and the goal before the outing, leads in technical terrain, manages the risk, and coaches the client. Falling stones, avalanches, crevasses and steep slopes are the dangers named by the French job sheet.",
'travel-agent':"The travel agent finds out what the customer wants, searches for offers, calculates the price, books, checks the travel documents and takes the first complaints. The wish of the customer is often vague, says the Dutch agreement, and the agent has to show what personal advice adds to the internet.",
'holiday-representative':"The representative meets holidaymakers on arrival, helps with the transfer, holds welcome meetings, sells activities, gives information, and deals with problems and emergencies.",
'event-planner':"The event planner finds out what the customer wants to achieve, arranges accommodation, transport, catering and security, negotiates with hotels, congress centres and speakers, and checks the bills afterwards.",
'casino-dealer':"The dealer runs a gaming table: collects the losing bets, computes the winning ones in the head, and pays. The French certificate adds the role of a neutral referee.",
'front-office-manager':"The front office manager answers for the reservations, the service at the desk, the night audit, the luggage and the safety watch, with the plans, the budget and the staff that go with them.",
'hairdresser':"The hairdresser talks with the customer and advises, plans the treatment, washes, colours, cuts, dries and shapes the hair, and keeps the customer's file up to date.",
'barber':"The barber asks what the customer wants, cuts and trims the hair, shaves or trims the beard, and shaves neck and temples with a razor. The instruments are cleaned and sterilised.",
'beautician':"The beautician analyses the skin, writes a treatment plan, advises, and treats face, body, hands and feet.",
'nail-technician':"The nail technician cleans, shapes and polishes nails, and works very close to the customer.",
'massage-therapist':"The massage therapist talks with the client about medical history, stress and pain, judges tissue, joints and strength, and massages muscles and soft tissue with hands and fingers.",
'fitness-instructor':"The fitness instructor assesses fitness, writes programmes, shows how machines and weights are used, corrects the movements and leads classes.",
'ski-instructor':"The ski instructor matches pupils to groups, plans the lessons, shows the techniques and helps pupils on and off the chairlift. Safety and the dangers off the pistes are part of the teaching.",
'dive-instructor':"The dive instructor teaches diving and leads dives. On the Andaman Islands every dive starts with a briefing on rules, depth, currents, ways in and out, and dangers.",
'lifeguard':"The lifeguard watches the water, enforces the rules, rescues swimmers and gives first aid. A British lifeguard describes the aim as spotting dangers before they happen, so that rescues stay rare.",
'driving-instructor':"The driving instructor plans a series of lessons and routes, teaches the controls, road safety and the law, and prepares the learner for the test. In Brazil the first lessons take place in closed places or quiet streets.",
'dog-groomer':"The groomer checks the health, temper, skin and parasites of the animal, washes and dries it, and cuts, plucks, clips or thins the coat by its type.",
'animal-care-worker':"The animal care worker feeds, cleans, grooms and exercises animals, checks their health and behaviour every day, and calls the vet when one is ill.",
'funeral-director':"The funeral director brings the dead into care, guides the family, and arranges the papers, the date, the place, the transport and the ceremony.",
'embalmer':"The embalmer preserves a body for a time, so that family and friends can see the dead person once more.",
}
SUB=[ # slug, old, new
('fast-food-crew-member',"The state counts for more than the employer in the US: the minimum wage in November 2026 was","In the US the minimum wage depends on the state: in November 2026 it was"),
('fast-food-crew-member',"Most crew members apply directly and learn the stations at work, one after the other.","A crew member can apply directly to the restaurant and learn the job at work."),
('butcher',"The trade is learnt with a knife in the hand. ",""),
('fishmonger',"Ice, water and cold: this is what sets the trade apart from other food shops.","The work is done with ice and water, in the cold."),
('cheesemaker',"An error costs a batch, and can make people ill.",""),
('kitchen-porter',"It is one of the easiest jobs to enter. ",""),
('waiter',"Everyone wants to eat at the same hour, so pressure comes in waves:","Pressure comes at the peaks:"),
('bartender',"A bar can hire a beginner for the glasses and the shelves and teach the rest.","A beginner can start in a bar and train there."),
('bartender',"Bars look at manners before diplomas. ",""),
('sommelier',"that suit the wine, not the worker","that suit the wine"),
('restaurant-manager',"Guests want more, the budget allows less, and the team stands between. ",""),
('hotel-receptionist',": a wrong date is a guest without a bed",""),
('hotel-housekeeper',"Employers choose people rather than papers. ",""),
('hotel-housekeeper',": a housekeeper is alone with the belongings of others",""),
('concierge',"The questions change less than the answers. After some years the concierge knows whom to call, and what each regular guest prefers.","The first Dutch level passes on information gathered by others; the second looks it up and keeps the contacts; the third knows the new places. In France what each guest prefers is recorded, so that requests can be foreseen."),
('concierge',"Few people begin as concierges. ",""),
('mountain-guide',"while everything around is changing. The clients change too: some become partners for life, with new goals each year.","in a changing environment. Many clients come back for years with new goals, and some become partners for life."),
('travel-agent',"In a shop the customer is a person with a dream. In business travel it is a firm: one employee books, another flies, and the work decides the dates. ",""),
('travel-agent',"In a shop the agent knows the faces. ","In a shop customers walk in or come by appointment. "),
('travel-agent',"Regular customers. They ask for the same person each year, and the agent knows how they travel before they sit down.","The Dutch seller keeps customer profiles and calls in an expert for difficult trips."),
('holiday-representative',"A network: hotel managers, bus companies, doctors, who answer the telephone because they know the caller. ",""),
('event-planner',"A network of suppliers who answer on a Sunday, and a memory of everything that once went wrong. The experienced planner speaks with the client; assistants handle the lists.","The size of the event and of the budget. A French senior project manager coordinates an event from the idea to the delivery, with staff and suppliers; the junior works in support or alone on a part. The second Dutch grade of event manager runs events of up to a thousand guests."),
('event-planner',"The planner answers for the work of others. The caterer is late, the sound fails, the client changes the number of guests on the last evening, and one person must find an answer with a smile. The budget is fixed as well, and many","The planner watches for problems on the day and hires and supervises the staff. Many"),
('travel-agent',"Difficult days are those of cancelled flights: the agent brings the bad news, looks for another solution, arranges the refund and takes the complaint.","Changes, cancellations and first complaints go through the agent too."),
('casino-dealer',"Losing guests. The dealer takes their money politely, hears the remarks, and shows nothing. The game harms a few of the people who play it. The dealer has to recognise the signs and tell the managers, and then goes on dealing to the others.","The dealer has to recognise the signs of addiction and report them to the managers, watch for cheating, and compute the winnings in the head."),
('front-office-manager',"Leading former colleagues. The new supervisor corrects the work of people who sat at the same desk, takes part in hiring them and in judging them, and writes a roster in which somebody has to work on Sunday.","The supervisor plans the day and the roster for a desk that is open round the clock, trains new colleagues and takes the second line of complaints, with pressure at the peaks."),
('hairdresser',"The body and the smile, both all day long. Hands are in water, in gloves, or in the same movement as an hour before. A customer who dislikes the result says so in front of the mirror;","Mostly standing, in one-sided postures, with chemical products: so the Dutch handbook describes the burdens of the work. Contact with customers adds its own;"),
('massage-therapist',"The therapist's own body is the tool. Pressure comes from hands, arms and back, for hours, while standing and bending. Time is short between two clients:","The pressure comes from the therapist's own hands. Time is short too:"),
('fitness-instructor',"The body is the model: a third","A third"),
('ski-instructor',"Cold, wind and responsibility at once. The instructor","The instructor"),
('front-office-manager',"The beginner solves the problem in front of the desk. The experienced manager notices that it comes back each Sunday, looks for the cause and changes the procedure.","The head of a Dutch front office is expected to find the problems that come back, to improve the procedures, and to carry out the proposals once they are approved."),
('hairdresser',"Everybody begins with other people's shampoo. The way from there to the first cut of one's own goes through a school, an apprenticeship, or both.","The way in goes through a school, an apprenticeship, or both."),
('hairdresser',"Scissors need no translation, but licences do. ",""),
('hairdresser',", and so is much of what is said in the chair",""),
('hairdresser',"A name and loyal customers are the capital of the trade.","From the chair the way leads to the management of a salon, to a salon of one's own, or to a speciality."),
('barber',"Speed first, without losing the line. Then the eye: an experienced barber judges from the beard and the hair what is possible, and says so before starting. Notes on each customer save the questions next time. Staying informed about new styles belongs to the job at every age.","The advanced French title asks for a diagnosis of beard and hair, a precise and highly structured fade, and a result in harmony with the face. Files of customers and the latest styles are on the US list of tasks."),
('barber',"The tools fit in a small case. ",""),
('barber',", and they are needed for the last neck of the day as for the first. The customer meanwhile wants to talk. Legs and shoulders carry the hours.","."),
('beautician',"A beginner follows the protocol of the treatment. With years the look at the skin becomes surer, and clients return for the person, not for the salon. ","A British therapist tells of a client who has come back for nine or ten years. "),
('beautician',"Clients lie down, close their eyes and show what they usually cover. ",""),
('nail-technician',"The hand is the same everywhere, but the rules are not. ","The rules differ from country to country. "),
('massage-therapist',"A client tells a stranger about pain, illness and stress. ",""),
('massage-therapist',"The hands are understood everywhere, the title is not. ","The rules on the title differ. "),
('driving-instructor',"There is no colleague in the car. ",""),
('driving-instructor',"Alone, but never by oneself.","Working alone."),
('animal-care-worker',"Animals eat on Sundays too. ",""),
('funeral-director',"Deaths keep no office hours. ",""),
('fitness-instructor',", because clients train before and after their own work",""),
]
dry='--dry' in sys.argv
import collections
T={}
def get(s):
    if s not in T: T[s]=open(B+s+'.tex').read()
    return T[s]
import textwrap
for s,new in OPEN.items():
    t=get(s); m=re.search(r'(\\section\{The job\}(?:\\label\{[^}]*\})?\s*\n)(.*?)(\s*% ledger:)',t,re.S)
    if not m or len(m.group(2))>700: print('OPEN?',s,m and len(m.group(2))); continue
    T[s]=t[:m.start(2)]+textwrap.fill(new,118)+t[m.end(2):]
for s,a,b in SUB:
    t=get(s); rx=re.compile(r'\s+'.join(re.escape(w) for w in a.split()))
    n=len(rx.findall(t))
    if n!=1: print('SUB?',n,s,a[:60]); continue
    def f(m):
        return b.rstrip() if b else ''
    t2=rx.sub(lambda m:b.strip() if b.strip() not in('',) else '',t); T[s]=t2
if not dry:
    for s,t in T.items(): open(B+s+'.tex','w').write(t)
    print('written',len(T))
