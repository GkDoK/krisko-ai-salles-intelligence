import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';
type Lead={id:string;company:string;industry:string;website:string|null;notes:string};
type Analysis={score:{score:number;priority:string};extraction:{evidence:Record<string,string>}};
type RecordItem={id:string;created_at:string;result:Analysis};
async function api<T>(path:string,body?:unknown):Promise<T>{
 const response=await fetch(path,body===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 if(!response.ok)throw new Error('Falha na API: '+response.status);
 return response.json();
}
function App(){
 const [leads,setLeads]=useState<Lead[]>([]),[selected,setSelected]=useState<Lead|null>(null),[history,setHistory]=useState<RecordItem[]>([]),[draft,setDraft]=useState<{subject:string;body:string}|null>(null),[error,setError]=useState(''),[busy,setBusy]=useState(false),[offset,setOffset]=useState(0);
 const load=async(n=offset)=>setLeads(await api<Lead[]>('/leads?limit=50&offset='+n));
 useEffect(()=>{load().catch(e=>setError(String(e)))},[]);
 async function run(fn:()=>Promise<void>){setBusy(true);setError('');try{await fn()}catch(e){setError(String(e))}finally{setBusy(false)}}
 async function choose(lead:Lead){setSelected(lead);setDraft(null);setHistory([]);setHistory(await api<RecordItem[]>('/leads/'+lead.id+'/analyses'))}
 return <main><header><small>KRISKO / INTELIGÊNCIA COMERCIAL</small><h1>Sales Intelligence</h1><p>Qualifique oportunidades com evidências e revisão humana.</p></header>
 {error&&<p role="alert">{error}</p>}
 <section><h2>Cadastrar empresa</h2><form onSubmit={e=>{e.preventDefault();const form=e.currentTarget;const f=new FormData(form);void run(async()=>{const lead=await api<Lead>('/leads',{company:f.get('company'),industry:f.get('industry'),website:f.get('website')||null,notes:f.get('notes')});form.reset();setOffset(0);await load(0);await choose(lead)})}}><input name="company" placeholder="Empresa" required maxLength={200}/><input name="industry" placeholder="Segmento" required maxLength={120}/><input name="website" placeholder="https://empresa.com" type="url"/><textarea name="notes" placeholder="Informações comerciais confirmadas" maxLength={10000}/><button disabled={busy}>Cadastrar</button></form></section>
 <div className="columns"><section><h2>Empresas nesta página: {leads.length}</h2>{leads.map(l=><button className="lead" key={l.id} disabled={busy} onClick={()=>void run(()=>choose(l))}>{l.company} · {l.industry}</button>)}<button disabled={busy||offset===0} onClick={()=>void run(async()=>{await load(offset-50);setOffset(offset-50)})}>Anterior</button> <button disabled={busy||leads.length<50} onClick={()=>void run(async()=>{await load(offset+50);setOffset(offset+50)})}>Próxima</button></section>
 <section><h2>{selected?.company||'Selecione uma empresa'}</h2>{selected&&<><p>{selected.notes}</p><button disabled={busy} onClick={()=>void run(async()=>{await api('/leads/'+selected.id+'/analyze',{});setHistory(await api<RecordItem[]>('/leads/'+selected.id+'/analyses'))})}>Analisar com IA</button> <button disabled={busy} onClick={()=>void run(async()=>{const result=await api<{draft:{subject:string;body:string}}>('/leads/'+selected.id+'/draft',{});setDraft(result.draft)})}>Gerar abordagem</button>{busy&&<p>Processando…</p>}{history.map(h=><article key={h.id}><h3>{h.result.score.score}/100 · {({low:'Baixa',medium:'Média',high:'Alta'} as Record<string,string>)[h.result.score.priority]}</h3><small>{new Date(h.created_at).toLocaleString('pt-BR')}</small>{Object.entries(h.result.extraction.evidence).filter(([,v])=>v).map(([k,v])=><p key={k}>{v}</p>)}</article>)}{draft&&<article><h3>{draft.subject}</h3><p className="draft">{draft.body}</p><small>Revise antes de enviar. Nenhum envio automático.</small></article>}</>}</section></div></main>
}
createRoot(document.getElementById('root')!).render(<App/>);
