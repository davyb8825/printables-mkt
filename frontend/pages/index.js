import useSWR from 'swr'
const fetcher = (...a) => fetch(...a).then(r => r.json())
export default function Home() {
  const { data, error } = useSWR('/api/products', fetcher)
  return (
    <main style={{fontFamily:'system-ui, sans-serif', maxWidth:900, margin:'40px auto', padding:'0 16px'}}>
      <h1>Printables Marketplace (MVP)</h1>
      <h2>Products</h2>
      {error && <p>Failed to load.</p>}
      {!data && <p>Loading…</p>}
      {data && data.length === 0 && <p>No products yet. Use the POST /api/products endpoint to add one.</p>}
      <ul style={{display:'grid', gridTemplateColumns:'repeat(auto-fill, minmax(260px, 1fr))', gap:16, listStyle:'none', padding:0}}>
        {data && data.map(p => (
          <li key={p.id} style={{border:'1px solid #ddd', borderRadius:12, padding:16}}>
            <div style={{fontSize:18, fontWeight:600}}>{p.title}</div>
            <div style={{color:'#666', margin:'8px 0'}}>{p.description?.slice(0,120)}{p.description?.length>120?'…':''}</div>
            <div style={{fontWeight:700}}>£{(p.price||0).toFixed(2)}</div>
            <small>Seller: {p.seller_id}</small>
          </li>
        ))}
      </ul>
    </main>
  )
}
