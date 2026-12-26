#!/usr/bin/env python3
"""Local bilingual structural check for Markdown original research. Does not judge scientific meaning.
Usage: python check_research_story.py paper.md [--map audit.json] [--out report.json] [--strict] [--journal ncomms]
See assets/templates/research-story-audit.md. No external services or project-specific data.
"""
import argparse,json,re,sys,hashlib
from pathlib import Path
sections={'摘要':'Abstract','概述':'Abstract','Summary':'Abstract','引言':'Introduction','前言':'Introduction','结果':'Results','研究结果':'Results','讨论':'Discussion','方法':'Methods','材料与方法':'Methods','Materials and methods':'Methods','Materials and Methods':'Methods'}
def sentences(x):
    cleaned=re.sub(r'\b(Fig|Figs|Eq|Dr|Prof|Mr|Mrs|al|e\.g|i\.e)\.',lambda m:m.group().replace('.','∯'),x)
    return [p.replace('∯','.') for p in re.split(r'(?<=[.!?])\s+|(?<=[。！？])\s*',cleaned) if p]
def length(x,zh):return len(re.findall(r'[\u3400-\u9fff]|[A-Za-z0-9]+(?:[.,]\d+)*%?',x)if zh else re.findall(r'\S+',x))
def check(path,plan=None,journal='general'):
    t=Path(path).read_text('utf-8-sig');zh=bool(re.search(r'^## +(摘要|引言|结果)\s*$',t,re.M));diagnostics=[];placeholders=[];paras={};heads=[];sec='';title='';cur=[];h=0;start=0
    def warn(code,msg):diagnostics.append({'check':code,'message':msg})
    def flush():
        if cur:paras[sec].append({'line':start,'heading':h,'text':' '.join(cur)});cur.clear()
    for ln,raw in enumerate(t.splitlines()+[''],1):
        x=raw.strip();placeholders.extend({'line':ln,'code':c} for c in re.findall(r'\[([A-Z]+\d+)\s*\|',x))
        if not x or x.startswith(('#','|','<!--')):
            flush()
            if x.startswith('# '):title=x[2:]
            elif x.startswith('## '):
                sec=sections.get(x[3:],x[3:]);paras.setdefault(sec,[]);h=0
            elif x.startswith('### ')and sec=='Results':
                h+=1;heads.append(x[4:])
            continue
        if sec not in ('Abstract','Introduction','Results','Discussion','Methods'):continue
        if not cur:start=ln
        cur.append(x)
    for k in ('Abstract','Introduction','Results','Discussion','Methods'):
        if not paras.get(k):warn('section',k+' missing or empty; for section-only work review just the supplied scope')
    if not title or title.lower() in {'title','标题','题名','论文标题'}:warn('title','Provide the actual scientific title in the level-one heading')
    if re.search(r'\b(implementation|framework|pipeline|algorithm|using|architecture|workflow)\b|基于.{0,20}(算法|技术|模型)|框架设计',title,re.I):warn('title','Check for a method-led title')
    if journal=='ncomms' and not zh and length(title,False)>15:warn('title','Over 15 words')
    abst=' '.join(p['text']for p in paras.get('Abstract',[]));ss=sentences(abst);count=length(abst,zh)
    if journal=='ncomms' and ((not zh and count>200) or re.search(r'\[\d+(?:[–, -]+\d+)*\]',abst)):warn('A','Check abstract length / citations')
    if len(paras.get('Introduction',[]))!=3:warn('I','Introduction should have three paragraphs; record any exception')
    if not heads:warn('H','No Results subheadings')
    for i,hd in enumerate(heads,1):
        if hd.endswith(('?','？')) or re.match(r'^(We |Here |Analysis of |Evaluation of |基于|分析方法)',hd,re.I):warn('H'+str(i),'Check if this states an actual finding')
        if not any(z['heading']==i for z in paras.get('Results',[])):warn('H'+str(i),'Empty subsection')
    result=paras.get('Results',[]);mapped=0;share=None
    for i,v in enumerate(result,1):
        if v['heading']==0:warn('R'+str(i),'Results passage without a finding heading')
    if plan:
        a=plan.get('layers',{});maps=plan.get('paragraphs',[]);allidx=[]
        if plan.get('draft_sha256')!=hashlib.sha256(t.encode('utf8')).hexdigest():warn('version','Manuscript changed; re-evaluate the audit map')
        if len(maps)!=len(result):warn('R','Map every Results paragraph individually')
        for k in ['A1','A2','A3','A4']:
            ids=a.get(k,[]);allidx+=ids
            if not ids or any(not isinstance(j,int)or j<1 or j>len(ss) for j in ids):warn(k,'Missing or invalid abstract sentence range')
        if allidx!=list(range(1,len(ss)+1)):warn('A','The four layers must cover the whole abstract in order')
        else:
            if len(a['A3']) not in (2,3):warn('A3','Expected 2–3 result sentences')
            if len(a['A4'])!=2:warn('A4','Check separate answer and consequence')
            share=round(sum(length(ss[z-1],zh)for z in a['A3'])/max(1,count),4)
            if not .25<=share<=.40:warn('A3','Check the proportion devoted to results; document a justified exception')
        anchors=plan.get('numeric_anchors',[])
        if len(anchors)>2:warn('A3','Check necessity of additional numbers')
        if any(not str(v).strip() or str(v) not in abst for v in anchors):warn('A3','Each declared numerical anchor must quote the abstract')
        if len(a.get('A2',[]))<2:warn('A2','Distinguish the insight from its design sentence')
        if len(plan.get('introduction_roles',[]))!=3:warn('I','Map I1–I3 explicitly')
        if plan.get('title_result_line') not in {z['line'] for z in result}:warn('title','Tie the title to an exact Results paragraph')
        ev=plan.get('anchor_evidence',[])
        if not isinstance(ev,list) or any(not isinstance(z,dict) for z in ev) or [z.get('token')for z in ev]!=anchors:warn('A3','Provide a matching evidence record for each anchor')
        elif any(not all(str(z.get(k,'')).strip()for k in ('source','cohort','estimand','assumptions'))for z in ev):warn('A3','Check source, population, estimand and conditions for each number')
        if not all(str(z).strip()for z in plan.get('introduction_roles',[])):warn('I','Do not leave an Introduction role blank')
        if len(set(anchors))!=len(anchors):warn('A3','Repeated numerical anchor; check whether each mention is needed')
        if any(str(z)not in ' '.join(ss[i-1]for i in a.get('A3',[])if isinstance(i,int) and 1<=i<=len(ss))for z in anchors):warn('A3','Map result numbers to the results layer')
        if re.search(r'\d',abst) and not str(plan.get('numeric_review','')).strip():warn('A3','Document the interpretation of numerical tokens')
        for i,(para,record)in enumerate(zip(result,maps),1):
            ok=True
            if record.get('line')!=para['line'] or not para['heading'] or record.get('heading')!=heads[para['heading']-1]:warn('R'+str(i),'Map the exact line and subheading');ok=False
            if len(set(str(record.get(k,'')) for k in 'BQDOI'))<3:warn('R'+str(i),'Use specific local excerpts for distinct reasoning functions');ok=False
            for k in 'BQDOI':
                f=record.get(k,'')
                if not f or f not in para['text']:warn('R'+str(i),k+' needs an exact local phrase');ok=False
            if not str(record.get('source','')).strip():warn('R'+str(i),'Missing evidence locator');ok=False
            mapped+=int(ok)
    else:warn('map','Audit the title, four layers, three introduction functions and B/Q/D/O/I. No semantic map supplied.')
    return {'file':Path(path).name,'language':'zh'if zh else 'en','title':title,'abstract_length':count,'abstract_sentences':len(ss),'abstract_result_share':share,'numeric_tokens_for_review':re.findall(r'\d+(?:[.,]\d+)*%?',abst),'introduction_paragraphs':len(paras.get('Introduction',[])),'result_headings':heads,'result_paragraphs':len(result),'matched_paragraphs':mapped,'author_fields':placeholders,'review_items':diagnostics,'note':'Structural checks and exact local text matches only. A reviewer must judge the title, the five scientific functions, novelty and validity. Fields are unresolved until author verification.'}
if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('files',type=Path,nargs='+');pa.add_argument('--map',dest='plan',type=Path);pa.add_argument('--journal',choices=['general','ncomms'],default='general');pa.add_argument('--out',type=Path);pa.add_argument('--strict',action='store_true');a=pa.parse_args()
    if a.plan and len(a.files)!=1:pa.error('Use one manuscript per --map')
    plan=json.loads(a.plan.read_text('utf-8-sig')) if a.plan else None;res=[check(p,plan,a.journal)for p in a.files];s=json.dumps(res,ensure_ascii=False,indent=2);print(s)
    if a.out:a.out.write_text(s+'\n','utf8')
    if a.strict and any(r['review_items']for r in res):sys.exit(1)
