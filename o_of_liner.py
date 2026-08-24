def findPaper(papers, name):
    for paper in papers:
        if paper == name:
            return True
    return False

papers = ['ritik', 'harsh', 'shivansh', 'ashish']
name =  'ritik'

result = findPaper(papers, name)

if result:
    print(f"paper found")
else:
    print("paper not found")
