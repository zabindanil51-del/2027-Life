from pathlib import Path
p=Path('/mnt/data/v48work/index.html')
s=p.read_text()
start=s.index('function jan30ProgramDays(){')
end=s.index('\nfunction showJan30ProgramOffer()', start)
new=r'''function jan30ProgramDays(){
 // 30 дней: шесть тренировочных дней, затем один день восстановления.
 // Упражнения подключаются поэтапно: все семь есть не позднее 18 января.
 const restDays=new Set([7,14,21,28]);
 const trainDays=Array.from({length:30},(_,i)=>i+1).filter(day=>!restDays.has(day));
 const progression={
  p:[8,9,10,10,12,12,14,15,16,16,18,20,20,22,22,24,25,26,28,30,32,34,36,40,44,48],
  s:[12,14,16,16,18,20,22,24,25,26,28,30,30,32,34,36,38,40,42,44,46,48,50,52,54,55],
  j:[10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,55],
  m:[5,6,8,10,12,14,16,18,20,22,24,26,28,30,32,35,38,42,45,50],
  c:[5,6,8,10,12,14,16,18,20,22,24,26,28,30,32,35],
  l:[4,5,6,8,10,12,14,16,18,20,22,24,26,28],
  pl:[15,20,25,30,35,40,45,50,55,60,70,75]
 };
 const first={p:0,s:0,j:5,m:7,c:10,l:12,pl:15};
 const names=[['p',['отжимание','отжимания','отжиманий']],['s',['приседание','приседания','приседаний']],['j',['джек','джека','джеков']],['m',['скалолаз','скалолаза','скалолазов']],['c',['скручивание','скручивания','скручиваний']],['l',['подъём ноги','подъёма ноги','подъёмов ног']]];
 const counted=(n,forms)=>{let v=n%100;if(v>=11&&v<=14)return forms[2];switch(n%10){case 1:return forms[0];case 2:case 3:case 4:return forms[1];default:return forms[2]}};
 const addDays=(n)=>{let dt=new Date(2026,11,30);dt.setDate(dt.getDate()+n-1);return dt.getFullYear()+'-'+String(dt.getMonth()+1).padStart(2,'0')+'-'+String(dt.getDate()).padStart(2,'0')};
 const tasks=[];
 for(let day=1;day<=30;day++){
  const date=addDays(day);
  if(restDays.has(day)){
   tasks.push({id:2027124000+day*10+1,date,name:'Отдохнуть и восстановить силы',done:false,origin:'day',program:'jan30',programDay:day});
   continue;
  }
  const ti=trainDays.indexOf(day);let idx=0;
  for(const [key,forms] of names){
   if(ti>=first[key]){const n=progression[key][ti-first[key]];if(n!=null)tasks.push({id:2027124000+day*10+(++idx),date,name:`Сделать ${n} ${counted(n,forms)}`,done:false,origin:'day',program:'jan30',programDay:day});}
  }
  if(ti>=first.pl){const n=progression.pl[ti-first.pl];if(n!=null)tasks.push({id:2027124000+day*10+7,date,name:`Стоять в планке ${n} секунд`,done:false,origin:'day',program:'jan30',programDay:day});}
 }
 // 29 января — дополнительное восстановление перед итоговой проверкой.
 tasks.push({id:2027124311,date:'2027-01-29',name:'Отдохнуть перед итоговой проверкой',done:false,origin:'day',program:'jan30',programDay:31});
 // 30 января — итоговая проверка, упражнения отдельными задачами.
 const finalTasks=[['Сделать 60 отжиманий',1],['Сделать 55 приседаний',2],['Сделать 60 джеков',3],['Сделать 60 скалолазов',4],['Сделать 30 скручиваний',5],['Сделать 30 подъёмов ног',6],['Стоять в планке 90 секунд',7]];
 for(const [name,n] of finalTasks)tasks.push({id:2027124320+n,date:'2027-01-30',name,done:false,origin:'day',program:'jan30',programDay:32});
 return tasks;
}'''
s=s[:start]+new+s[end:]
s=s.replace('Упражнения подключаются постепенно, между тренировками — дни восстановления. 30 января — итоговая проверка.','Упражнения подключаются постепенно. Шесть тренировочных дней подряд, затем один день восстановления. 30 января — итоговая проверка.')
s=s.replace('life2027_jan30_program_decision_v1','life2027_jan30_program_decision_v2')
s=s.replace('// v47: migrate any accepted older challenge into independent daily exercise tasks.','// v48: migrate accepted challenge to six training days, then one recovery day; rebuild separate tasks.')
# Ensure program repair is invoked on startup; preserve the existing invocation pattern.
p.write_text(s)
