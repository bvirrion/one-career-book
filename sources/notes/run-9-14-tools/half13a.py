"""Half 13A: slugs in the order of the book, by group."""
import re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')
G={g:re.findall(r'^\\input\{parts/book13/careers/([\w-]+)',open(f'{R}/parts/book13/groups/{g}.tex').read(),re.M) for g in ('architecture-and-space','visual-design','crafts','writing-and-art')}
A=[s for g in G.values() for s in g]
