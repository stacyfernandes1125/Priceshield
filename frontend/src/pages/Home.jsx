import { useState } from 'react';
import SearchBar from '../components/SearchBar';
import BestDealCard from '../components/BestDealCard';
import ProductCard from '../components/ProductCard';
import { searchProducts } from '../api';

const Home = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [data, setData] = useState(null);
  const [timestamp, setTimestamp] = useState(null);

  const handleSearch = async (query) => {
    setLoading(true);
    setError(null);
    setData(null);

    try {
      const result = await searchProducts(query);
      console.log('API RESPONSE:', result); // DEBUG

      if (result && result.results && result.results.length > 0) {
        setData(result);
        setTimestamp(new Date().toLocaleString());
      } else {
        setError('No results found. Try another product.');
      }
    } catch (err) {
      console.error(err);
      setError('Server error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const cheapestPrice =
    data && data.results
      ? Math.min(...data.results.map(p => p.numeric_price))
      : null;

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow-sm py-6">
        <h1 className="text-center text-3xl font-bold text-gray-800">
          PriceShield – Smart Price Finder
        </h1>
      </header>

      <main className="container mx-auto px-4 py-8">
        <SearchBar onSearch={handleSearch} loading={loading} />

        {loading && (
          <div className="text-center mt-6">
            <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500"></div>
            <p className="mt-2 text-gray-600">Searching...</p>
          </div>
        )}

        {error && (
          <div className="text-center text-red-600 bg-red-100 border border-red-300 rounded-lg p-4 mt-6 mb-8">
            {error}
          </div>
        )}

        {data && !loading && (
          <>
            <div className="text-center mb-4">
              <h2 className="text-xl font-semibold">
                Results for "{data.product}"
              </h2>
              {timestamp && (
                <p className="text-sm text-gray-500">
                  Last checked: {timestamp}
                </p>
              )}
            </div>

            <BestDealCard
              bestPrice={data.best_price}
              bestSite={data.best_site}
              totalSources={data.total_sources}
            />

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mt-6">
              {data.results.map((product, index) => (
                <ProductCard
                  key={index}
                  product={product}
                  isCheapest={product.numeric_price === cheapestPrice}
                />
              ))}
            </div>
          </>
        )}
      </main>

      <footer className="text-center py-4 text-gray-500 text-sm">
        Powered by Gemini + Crawl4AI + FastAPI
      </footer>
    </div>
  );
};

export default Home;
