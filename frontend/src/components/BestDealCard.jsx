const BestDealCard = ({ bestPrice, bestSite, totalSources }) => {
  return (
    <div className="bg-green-100 border border-green-300 rounded-lg p-6 mb-8 text-center shadow-md">
      <div className="text-green-800 font-bold text-lg mb-2">BEST DEAL</div>
      <div className="text-3xl font-bold text-green-900 mb-2">{bestPrice}</div>
      <div className="text-gray-700">from {bestSite}</div>
      <div className="text-sm text-gray-500 mt-2">Found in {totalSources} sources</div>
    </div>
  );
};

export default BestDealCard;