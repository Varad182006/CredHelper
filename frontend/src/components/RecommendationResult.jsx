import React from 'react';

/**
 * Display single card recommendation results.
 */
const RecommendationResult = ({ recommendation }) => {
  if (!recommendation) return null;

  const { recommended_card, all_cards_ranking } = recommendation;

  return (
    <div className="space-y-6 animate-slide-up">
      {/* Recommended Card Highlight */}
      <div className="glass-card p-6 border-accent-500/30">
        <div className="flex items-center gap-3 mb-4">
          <div className="w-10 h-10 rounded-full bg-accent-500/20 flex items-center justify-center">
            <svg className="w-6 h-6 text-accent-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
            </svg>
          </div>
          <h3 className="text-xl font-bold text-white">Best Card for You</h3>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <h4 className="text-2xl font-bold text-white mb-1">{recommended_card.card_name}</h4>
            <p className="text-white/60 mb-4">{recommended_card.bank}</p>

            <div className="space-y-2">
              <div className="flex justify-between">
                <span className="text-white/60">Annual Points:</span>
                <span className="text-accent-400 font-bold text-lg">
                  {recommended_card.total_annual_points.toLocaleString()}
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-white/60">Annual Fee:</span>
                <span className="text-white font-medium">
                  {recommended_card.annual_fee === 0 ? 'Free' : `₹${recommended_card.annual_fee}`}
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-white/60">Net Value:</span>
                <span className="text-accent-400 font-bold">
                  {recommended_card.net_value.toLocaleString()} pts
                </span>
              </div>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="bg-white/5 rounded-lg p-4">
              <p className="text-white/60 text-sm mb-1">Food</p>
              <p className="text-2xl font-bold text-white">{recommended_card.food_points.toLocaleString()}</p>
            </div>
            <div className="bg-white/5 rounded-lg p-4">
              <p className="text-white/60 text-sm mb-1">Travel</p>
              <p className="text-2xl font-bold text-white">{recommended_card.travel_points.toLocaleString()}</p>
            </div>
            <div className="bg-white/5 rounded-lg p-4">
              <p className="text-white/60 text-sm mb-1">Shopping</p>
              <p className="text-2xl font-bold text-white">{recommended_card.shopping_points.toLocaleString()}</p>
            </div>
            <div className="bg-white/5 rounded-lg p-4">
              <p className="text-white/60 text-sm mb-1">Other</p>
              <p className="text-2xl font-bold text-white">{recommended_card.other_points.toLocaleString()}</p>
            </div>
          </div>
        </div>
      </div>

      {/* Full Ranking */}
      <div className="glass-card p-6">
        <h3 className="text-lg font-semibold text-white mb-4">All Cards Ranked</h3>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-white/10">
                <th className="text-left py-3 px-4 text-white/60 font-medium">#</th>
                <th className="text-left py-3 px-4 text-white/60 font-medium">Card</th>
                <th className="text-right py-3 px-4 text-white/60 font-medium">Food</th>
                <th className="text-right py-3 px-4 text-white/60 font-medium">Travel</th>
                <th className="text-right py-3 px-4 text-white/60 font-medium">Shopping</th>
                <th className="text-right py-3 px-4 text-white/60 font-medium">Total</th>
                <th className="text-right py-3 px-4 text-white/60 font-medium">Fee</th>
              </tr>
            </thead>
            <tbody>
              {all_cards_ranking.map((card, index) => (
                <tr
                  key={card.card_id}
                  className={`border-b border-white/5 hover:bg-white/5 ${
                    index === 0 ? 'bg-accent-500/10' : ''
                  }`}
                >
                  <td className="py-3 px-4 text-white">
                    {index === 0 ? (
                      <span className="text-accent-400 font-bold">✓</span>
                    ) : (
                      <span className="text-white/40">{index + 1}</span>
                    )}
                  </td>
                  <td className="py-3 px-4">
                    <div>
                      <p className="text-white font-medium">{card.card_name}</p>
                      <p className="text-white/40 text-sm">{card.bank}</p>
                    </div>
                  </td>
                  <td className="text-right py-3 px-4 text-white/60">
                    {card.food_points.toLocaleString()}
                  </td>
                  <td className="text-right py-3 px-4 text-white/60">
                    {card.travel_points.toLocaleString()}
                  </td>
                  <td className="text-right py-3 px-4 text-white/60">
                    {card.shopping_points.toLocaleString()}
                  </td>
                  <td className="text-right py-3 px-4">
                    <span className={`font-bold ${index === 0 ? 'text-accent-400' : 'text-white'}`}>
                      {card.total_annual_points.toLocaleString()}
                    </span>
                  </td>
                  <td className="text-right py-3 px-4 text-white/60">
                    {card.annual_fee === 0 ? 'Free' : `₹${card.annual_fee}`}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default RecommendationResult;
