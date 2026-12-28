import sys;sys.path.insert(0,'sources/notes/book9-closing')
import ed,re
L=[
('chartered-accountant',"the campus programme of the institute, then a guide.","the campus programme of the institute, then a recruiter's guide for large firms."),
('external-auditor',"the campus programme of the institute, then a guide.","the campus programme of the institute, then a recruiter's guide for large firms."),
('corporate-tax-manager',"India: a guide after five, ten and more than fifteen years of work.","India: a recruiter's guide for large companies after five, ten and more than fifteen years of work."),
('credit-controller',"public banks, then a guide for shared service centres.","public banks, then a recruiter's guide for the shared service centres of large firms."),
('financial-controller',"India: a guide for large companies","India: a recruiter's guide for large companies"),
('chief-financial-officer',"India: a guide for its smallest group of firms.","India: a recruiter's guide for large companies, its smallest group of firms."),
('internal-auditor',"at the start, then a guide for internal audit.","at the start, then a recruiter's guide for internal audit in large firms."),
('investment-operations-analyst',"at the start, then the guide's band for trade support.","at the start, then the band for trade support in a recruiter's guide for large banks and their service firms."),
('fund-administrator',"at the start, then the guide's band for fund administration.","at the start, then the band for fund administration in a recruiter's guide for large banks and their service firms."),
('it-auditor',"India: one vacancy and a guide for internal audit in banks.","India: one vacancy and a recruiter's guide for internal audit in large banks."),
('management-accountant',"at the start, then a guide for shared service centres.","at the start, then a recruiter's guide for the shared service centres of large firms."),
('product-controller',"for the first years, then a guide for product control.","for the first years, then a recruiter's guide for product control in large banks."),
('regulatory-reporting-analyst',"and the Reserve Bank, then a guide for this work.","and the Reserve Bank, then a recruiter's guide for this work in multinational banks."),
('settlements-analyst',"for the first years, then a recruiter's guide.","for the first years, then a recruiter's guide for large banks."),
('tax-adviser',"India and Indonesia: guides by years.","India: a recruiter's guide for large firms, by years. Indonesia: a guide by years."),
('treasury-analyst',"India: a guide by years.","India: a recruiter's guide for large firms, by years."),
('financial-analyst',"India: a guide for graduates of leading business schools.","India: a recruiter's guide for graduates of the leading business schools, who are hired by large firms."),
('accounts-payable-clerk',"then a guide for shared service centres, which stand","then a recruiter's guide for shared service centres of large firms, which stand"),
('investment-banker',"Portugal and India use guides that give pay by rank, and this book places the ranks at the years.","Portugal and India use recruiters' guides, the Indian one for banks and large firms, that give pay by rank; this book places the ranks at the years."),
('private-equity-associate',"India at entry is a public pension trust.","India at entry is a public pension trust; the later points come from a recruiter's guide, its smallest funds."),
('venture-capitalist',"India at entry is a public pension trust.","India at entry is a public pension trust; the later points come from a recruiter's guide, its smallest private-equity funds."),
('forensic-accountant',"Spain, Portugal and India: guides for auditors or for work against financial crime.","Spain and Portugal: guides for auditors or for work against financial crime. India: a recruiter's guide for work against financial crime in large banks."),
]
ed.run(L)
