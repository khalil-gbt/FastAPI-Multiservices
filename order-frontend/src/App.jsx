import React, { useState, useEffect } from 'react'
import './index.css'

function App() {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [message, setMessage] = useState('')

  useEffect(() => {
    fetchProducts()
  }, [])

  const fetchProducts = async () => {
    try {
      const res = await fetch('http://127.0.0.1:8000/products')
      const data = await res.json()
      setProducts(data)
      setLoading(false)
    } catch (err) {
      console.error("Failed to fetch products", err)
      setLoading(false)
    }
  }

  const placeOrder = async (productId) => {
    try {
      const res = await fetch('http://127.0.0.1:8001/orders', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id: productId, quantity: 1 })
      })

      if (res.ok) {
        showMessage('Order placed successfully!')
        fetchProducts() // Refresh stock
      } else {
        showMessage('Order failed. Try again.')
      }
    } catch (err) {
      showMessage('Service unavailable.')
    }
  }

  const showMessage = (msg) => {
    setMessage(msg)
    setTimeout(() => setMessage(''), 3000)
  }

  return (
    <div className="container">
      <header>
        <h1>GLOWBUG STORE</h1>
        <p className="subtitle">Premium microservice-powered commerce</p>
      </header>

      {loading ? (
        <div style={{ textAlign: 'center', padding: '4rem' }}>Scanning inventory...</div>
      ) : (
        <div className="products-grid">
          {products.length === 0 ? (
            <div style={{ gridColumn: '1/-1', textAlign: 'center', color: '#666' }}>
              The store is currently empty. Check back later.
            </div>
          ) : (
            products.map(product => (
              <div key={product.id} className="product-card">
                <div className="product-name">{product.name}</div>
                <div className="product-price">${product.price.toFixed(2)}</div>
                <span className={`stock-tag ${product.quantity <= 0 ? 'out-of-stock' : ''}`}>
                  {product.quantity > 0 ? `${product.quantity} in stock` : 'Sold Out'}
                </span>
                <button 
                  className="buy-button" 
                  onClick={() => placeOrder(product.id)}
                  disabled={product.quantity <= 0}
                >
                  {product.quantity > 0 ? 'Purchase Now' : 'Out of Stock'}
                </button>
              </div>
            ))
          )}
        </div>
      )}

      {message && <div className="feedback">{message}</div>}
    </div>
  )
}

export default App
