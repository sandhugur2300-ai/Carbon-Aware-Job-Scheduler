import argparse,json
def schedule(intensity,tasks):
 slots=sorted(enumerate(intensity),key=lambda x:(x[1],x[0])); used=set();out=[]
 for task in sorted(tasks,key=lambda t:-t['duration']):
  duration=task['duration'];candidates=[]
  for start in range(len(intensity)-duration+1):
   hours=range(start,start+duration)
   if not any(h in used for h in hours):candidates.append((sum(intensity[h] for h in hours),start))
  if not candidates:out.append({'task':task['name'],'status':'unscheduled'});continue
  score,start=min(candidates);used.update(range(start,start+duration));out.append({'task':task['name'],'start_hour':start,'estimated_intensity_sum':score})
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('json_file');a=p.parse_args();data=json.load(open(a.json_file));print(json.dumps(schedule(data['intensity'],data['tasks']),indent=2))
