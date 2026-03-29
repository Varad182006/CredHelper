import React, { useState } from 'react';
import { useCards } from '../context/CardContext';
import Sidebar from '../components/Sidebar';
import CardList from '../components/CardList';

const CardsPage = () => {
  const { cards, loading, error } = useCards();
  const [mobileOpen, setMobileOpen] = useState(false);
  const [filters, setFilters] = useState({
    bank: '',
    maxFee: null,
    cardType: '',
  });

  const banks = [...new Set(cards.map((c) => c.bank))];
  const cardTypes = [...new Set(cards.map((c) => c.card_type).filter(Boolean))];

  const filteredCards = cards.filter((card) => {
    if (filters.bank && !card.bank.toLowerCase().includes(filters.bank.toLowerCase())) {
      return false;
    }
    if (filters.maxFee !== null && card.annual_fee > filters.maxFee) {
      return false;
    }
    if (filters.cardType && card.card_type !== filters.cardType) {
      return false;
    }
    return true;
  });

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      <Sidebar mobileOpen={mobileOpen} setMobileOpen={setMobileOpen} />

      <div className="lg:ml-64 min-h-screen">
        {/* Mobile Header */}
        <header className="lg:hidden glass-card m-4 rounded-xl p-4 flex items-center justify-between">
          <button
            onClick={() => setMobileOpen(true)}
            className="p-2 text-white/60 hover:text-white"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
            </svg>
          </button>
          <h1 className="text-white font-bold text-lg">PointsOptimizer</h1>
          <div className="w-10" />
        </header>

        <main className="p-4 lg:p-8">
          {/* Page Header */}
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-white mb-2">All Credit Cards</h1>
            <p className="text-white/60">Browse and compare all available credit cards</p>
          </div>

          {/* Filters */}
          <div className="glass-card p-6 mb-8">
            <h3 className="text-lg font-semibold text-white mb-4">Filters</h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-medium text-white/80 mb-2">Bank</label>
                <select
                  value={filters.bank}
                  onChange={(e) => setFilters({ ...filters, bank: e.target.value })}
                  className="glass-input w-full px-4 py-3"
                >
                  <option value="">All Banks</option>
                  {banks.map((bank) => (
                    <option key={bank} value={bank}>
                      {bank}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-white/80 mb-2">Max Annual Fee</label>
                <select
                  value={filters.maxFee || ''}
                  onChange={(e) =>
                    setFilters({ ...filters, maxFee: e.target.value ? Number(e.target.value) : null })
                  }
                  className="glass-input w-full px-4 py-3"
                >
                  <option value="">Any</option>
                  <option value="0">Free Only</option>
                  <option value="500">Up to ₹500</option>
                  <option value="1000">Up to ₹1,000</option>
                  <option value="3000">Up to ₹3,000</option>
                  <option value="5000">Up to ₹5,000</option>
                  <option value="10000">Up to ₹10,000</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-white/80 mb-2">Card Type</label>
                <select
                  value={filters.cardType}
                  onChange={(e) => setFilters({ ...filters, cardType: e.target.value })}
                  className="glass-input w-full px-4 py-3"
                >
                  <option value="">All Types</option>
                  {cardTypes.map((type) => (
                    <option key={type} value={type}>
                      {type}
                    </option>
                  ))}
                </select>
              </div>
            </div>

            {/* Clear Filters */}
            {(filters.bank || filters.maxFee !== null || filters.cardType) && (
              <button
                onClick={() => setFilters({ bank: '', maxFee: null, cardType: '' })}
                className="mt-4 text-sm text-primary-400 hover:text-primary-300"
              >
                Clear all filters
              </button>
            )}
          </div>

          {/* Results Count */}
          <div className="mb-4 flex items-center justify-between">
            <p className="text-white/60">
              Showing <span className="text-white font-medium">{filteredCards.length}</span> cards
            </p>
          </div>

          {/* Card List */}
          <CardList cards={filteredCards} loading={loading} error={error} />
        </main>
      </div>
    </div>
  );
};

export default CardsPage;
