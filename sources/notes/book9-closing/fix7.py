import sys,re;sys.path.insert(0,'sources/notes/book9-closing');from ed import *
run([
('sales-trader','\\paragraph{Between client and trader (\\cref{ch:trader}).}','\\paragraph{Between client and trader.}'),
('personal-banker','New accounts clerks (\\cref{ch:accounts-clerk}) in the US','New accounts clerks in the US'),
('private-banker',"A relationship manager (\\cref{ch:relationship-manager})'s customers","A relationship manager's customers"),
('property-valuer','A real estate investment analyst (\\cref{ch:investment-analyst}) uses','A real estate investment analyst uses'),
])
