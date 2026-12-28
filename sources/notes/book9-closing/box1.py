import sys;sys.path.insert(0,'sources/notes/book9-closing');from ed import *
C='Brazil: pay that %s stated in their CVs on a career portal, from beginners to experienced staff; the national median stands at five years.'
C2='For Brazil they are what %s stated in their CVs on a career portal, from beginners to experienced staff, with the national median at five years.'
run([
('investment-operations-analyst','Brazil, Indonesia and Saudi Arabia: averages and bands for finance posts.',C%'middle-office analysts'+' Indonesia and Saudi Arabia: averages and bands for finance posts.'),
('it-auditor','Brazil: wages of auditors in new contracts and of information security analysts.',C%'systems auditors'),
('external-auditor','Brazil: averages of a job board.',C%'external auditors'),
('internal-auditor','Brazil: wages in new contracts of all auditors.',C%'internal auditors'),
('accounts-clerk','Brazil: averages of a job board.',C%'accounting assistants'),
('payroll-administrator','Brazil: averages of a job board.',C%'payroll analysts'),
('treasury-analyst','Brazil: averages by title on a job board.',C%'treasury analysts'),
('management-accountant','Brazil: averages of a job board.',C%'controlling analysts'),
('credit-controller','Brazil: averages of a job board.',C%'credit and collection analysts'),
('mortgage-underwriter','Brazil: new contracts of technicians for home loans, and the average of a job board.',C%'home-loan analysts'),
('relationship-manager','Brazil goes on from the floor of its agreement to the wages of newly hired account managers.',C2%'bank managers for business customers'),
('personal-banker',"Spain and Portugal show agreements of the banks that describe this work, Brazil the floor of its agreement. In the Netherlands this book places the job in a scale of the bank agreement. For Brazil the pay of newly hired account managers follows the floor of the agreement. France uses a recruiter's guide for Paris that states years of experience; the regions are 5 to 20\\,\\% lower.",
 'Spain and Portugal show agreements of the banks that describe this work. In the Netherlands this book places the job in a scale of the bank agreement. '+C2%'bank managers for private customers'+' France uses the national table by age for the commercial staff who look after the customers of banks.'),
('financial-planner','Spain and Brazil use the agreements of the banks, which do not name the post, Portugal','Spain uses the agreement of the banks, which does not name the post, Brazil the pay that financial planners stated in their CVs on a career portal, Portugal'),
('trade-finance-specialist','Spain, Portugal, Brazil and the Netherlands use the agreements of the banks, which do not name the post.','Spain, Portugal and the Netherlands use the agreements of the banks, which do not name the post. '+C2%'foreign-exchange analysts, who handle letters of credit,'),
('trader','India the officers of a public bank who stay in the first grade,','India the officers of a public bank in its first grade,'),
('equity-research-analyst','India the officers of a public bank and, from five years on, the highest pay of a research lead on contract there, which is a change of post and not a rise,','India the officers of a public bank, then the highest pay of an investment specialist and, at ten years, of a research lead on contract there; each step is a change of post and not a rise,'),
])
boxes()
