const ProductCard = ({ product, isCheapest }) => {
  return (
    <div className={`bg-white border rounded-lg p-4 shadow-md hover:shadow-lg transition-shadow ${isCheapest ? 'border-green-500' : 'border-gray-200'}`}>
      <h3 className="font-semibold text-lg mb-2">{product.title}</h3>
      <p className="text-gray-600 mb-2">{product.site}</p>
      <p className="text-2xl font-bold text-green-600 mb-2">{product.price}</p>
      <p className="text-yellow-500 mb-4">⭐ {product.rating}</p>
      <a
        href={product.url}
        target="_blank"
        rel="noopener noreferrer"
        className="inline-block bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600"
      >
        View Product
      </a>
    </div>
  );
};

export default ProductCard;