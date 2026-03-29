import React from 'react';

/**
 * Display combo (multi-card) recommendation results.
 */
const ComboResult = ({ recommendation }) => {
  if (!recommendation) return null;

  const {
    card_combination,
    total_annual_points,
    total_annual_fees,
    net_value,
    comparison_single_card,
    savings_vs_single,
  } = recommendation;

  // Category icons
  const categoryIcons = {
    food: (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
      </svg>
    ),
    travel: (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
    ),
    shopping: (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z" />
      </svg>
    ),
    other: (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
      </svg>
    ),
  };

  const categoryColors = {
    food: 'bg-blue-500/20 text-blue-400',
    travel: 'bg-purple-500/20 text-purple-400',
    shopping: 'bg-green-500/20 text-green-400',
    other: 'bg-orange-500/20 text-orange-400',
  };

  return (
    <div className="space-y-6 animate-slide-up">
      {/* Combo Header */}
      <div className="glass-card p-6 border-accent-500/30">
        <div className="flex items-center gap-3 mb-4">
          <div className="w-10 h-10 rounded-full bg-accent-500/20 flex items-center justify-center">
            <svg className="w-6 h-6 text-accent-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
            </svg>
          </div>
          <div>
            <h3 className="text-xl font-bold text-white">Optimal Card Combination</h3>
            <p className="text-white/60 text-sm">Maximize rewards by using multiple cards strategically</p>
          </div>
        </div>

        {/* Summary Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6">
          <div className="bg-white/5 rounded-lg p-4 text-center">
            <p className="text-white/60 text-sm mb-1">Total Points</p>
            <p className="text-2xl font-bold text-accent-400">{total_annual_points.toLocaleString()}</p>
          </div>
          <div className="bg-white/5 rounded-lg p-4 text-center">
            <p className="text-white/60 text-sm mb-1">Total Fees</p>
            <p className="text-2xl font-bold text-white">{total_annual_fees === 0 ? 'Free' : `₹${total_annual_fees}`}</p>
          </div>
          <div className="bg-white/5 rounded-lg p-4 text-center">
            <p className="text-white/60 text-sm mb-1">Net Value</p>
            <p className="text-2xl font-bold text-accent-400">{net_value.toLocaleString()}</p>
          </div>
          <div className="bg-white/5 rounded-lg p-4 text-center">
            <p className="text-white/60 text-sm mb-1">Cards Used</p>
            <p className="text-2xl font-bold text-white">{card_combination.length}</p>
          </div>
        </div>

        {/* Savings badge */}
        {savings_vs_single > 0 && (
          <div className="mt-4 inline-flex items-center gap-2 px-4 py-2 rounded-full bg-accent-500/20 border border-accent-500/30">
            <svg className="w-4 h-4 text-accent-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
            </svg>
            <span className="text-accent-300 font-medium">
              +{savings_vs_single.toLocaleString()} more than single card
            </span>
          </div>
        )}
      </div>

      {/* Card Breakdown */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {card_combination.map((card, index) => (
          <div key={`${card.card_id}-${card.assigned_category}`} className="glass-card p-5">
            <div className="flex items-start justify-between mb-4">
              <div>
                <h4 className="font-semibold text-white">{card.card_name}</h4>
                <p className="text-white/60 text-sm">{card.bank}</p>
              </div>
              <span className={`px-3 py-1 rounded-full text-xs font-medium capitalize ${categoryColors[card.assigned_category]}`}>
                {categoryIcons[card.assigned_category]}
                <span className="ml-1">{card.assigned_category}</span>
              </span>
            </div>

            <div className="space-y-2 text-sm">
              <div className="flex justify-between">
                <span className="text-white/60">Category Spending:</span>
                <span className="text-white font-medium">₹{card.category_spending.toLocaleString()}/yr</span>
              </div>
              <div className="flex justify-between">
                <span className="text-white/60">Points Earned:</span>
                <span className="text-accent-400 font-bold">{card.points_earned.toLocaleString()}</span>
              </div>
              <div className="flex justify-between pt-2 border-t border-white/10">
                <span className="text-white/60">Annual Fee:</span>
                <span className="text-white font-medium">
                  {card.annual_fee === 0 ? 'Free' : `₹${card.annual_fee}`}
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Comparison with single card */}
      {comparison_single_card && (
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4">Comparison</h3>
          <div className="grid grid-cols-2 gap-4">
            <div className="bg-white/5 rounded-lg p-4">
              <p className="text-white/60 text-sm mb-2">Single Best Card</p>
              <p className="text-white font-medium mb-1">{comparison_single_card.card_name}</p>
              <p className="text-2xl font-bold text-white">{comparison_single_card.total_annual_points.toLocaleString()} pts</p>
            </div>
            <div className="bg-accent-500/10 rounded-lg p-4 border border-accent-500/30">
              <p className="text-accent-300 text-sm mb-2">Card Combination</p>
              <p className="text-white font-medium mb-1">{card_combination.length} Cards</p>
              <p className="text-2xl font-bold text-accent-400">{total_annual_points.toLocaleString()} pts</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default ComboResult;
