import React from 'react';

/**
 * Display list of all available credit cards with filtering.
 */
const CardList = ({ cards, loading, error }) => {
  if (loading) {
    return (
      <div className="flex items-center justify-center py-12">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-400"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-12 text-red-300">
        {error}
      </div>
    );
  }

  // Group cards by bank
  const cardsByBank = cards.reduce((acc, card) => {
    if (!acc[card.bank]) {
      acc[card.bank] = [];
    }
    acc[card.bank].push(card);
    return acc;
  }, {});

  return (
    <div className="space-y-8">
      {Object.entries(cardsByBank).map(([bank, bankCards]) => (
        <div key={bank}>
          <h3 className="text-lg font-semibold text-white mb-4">{bank}</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {bankCards.map((card) => (
              <div
                key={card.id}
                className="glass-card p-5 hover:bg-white/15 transition-all duration-200 cursor-pointer"
              >
                <div className="flex items-start justify-between mb-3">
                  <div>
                    <h4 className="font-semibold text-white">{card.name}</h4>
                    <span className="text-xs text-white/50 bg-white/10 px-2 py-1 rounded-full">
                      {card.card_type || 'Standard'}
                    </span>
                  </div>
                </div>

                <div className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span className="text-white/60">Food:</span>
                    <span className="text-white font-medium">{card.food_reward_rate}x</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-white/60">Travel:</span>
                    <span className="text-white font-medium">{card.travel_reward_rate}x</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-white/60">Shopping:</span>
                    <span className="text-white font-medium">{card.shopping_reward_rate}x</span>
                  </div>
                  <div className="flex justify-between pt-2 border-t border-white/10">
                    <span className="text-white/60">Annual Fee:</span>
                    <span className="text-white font-medium">
                      {card.annual_fee === 0 ? 'Free' : `₹${card.annual_fee}`}
                    </span>
                  </div>
                </div>

                {card.welcome_bonus > 0 && (
                  <div className="mt-3 pt-3 border-t border-white/10">
                    <span className="text-xs text-accent-400">
                      +{card.welcome_bonus} welcome bonus
                    </span>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
};

export default CardList;
