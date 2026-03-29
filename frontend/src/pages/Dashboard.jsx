import React, { useState } from 'react';
import { useCards } from '../context/CardContext';
import Sidebar from '../components/Sidebar';
import SpendingForm from '../components/SpendingForm';
import RecommendationResult from '../components/RecommendationResult';
import ComboResult from '../components/ComboResult';
import RewardChart from '../components/RewardChart';
import ComparisonChart from '../components/ComparisonChart';

const Dashboard = () => {
  const { getRecommendation, getComboRecommendation, cards } = useCards();
  const [loading, setLoading] = useState(false);
  const [singleRecommendation, setSingleRecommendation] = useState(null);
  const [comboRecommendation, setComboRecommendation] = useState(null);
  const [mobileOpen, setMobileOpen] = useState(false);

  const handleGetRecommendations = async (spending) => {
    setLoading(true);
    setSingleRecommendation(null);
    setComboRecommendation(null);

    // Get both single and combo recommendations
    const [singleResult, comboResult] = await Promise.all([
      getRecommendation(spending),
      getComboRecommendation(spending),
    ]);

    if (singleResult.success) {
      setSingleRecommendation(singleResult.data);
    }
    if (comboResult.success) {
      setComboRecommendation(comboResult.data);
    }

    setLoading(false);
  };

  // Prepare chart data from recommendations
  const getChartData = () => {
    if (!singleRecommendation) return [];

    return singleRecommendation.all_cards_ranking.slice(0, 5).map((card) => ({
      name: card.card_name.split(' ').slice(-1)[0], // Last word of card name
      food: Math.round(card.food_points),
      travel: Math.round(card.travel_points),
      shopping: Math.round(card.shopping_points),
      other: Math.round(card.other_points),
    }));
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      <Sidebar mobileOpen={mobileOpen} setMobileOpen={setMobileOpen} />

      {/* Main Content */}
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
          <div className="w-10" /> {/* Spacer for centering */}
        </header>

        <main className="p-4 lg:p-8">
          {/* Page Header */}
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-white mb-2">Dashboard</h1>
            <p className="text-white/60">Find the best credit cards for your spending pattern</p>
          </div>

          <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
            {/* Left Column - Input Form */}
            <div className="xl:col-span-1">
              <SpendingForm onSubmit={handleGetRecommendations} loading={loading} />

              {/* Quick Stats */}
              <div className="glass-card p-6 mt-6">
                <h3 className="text-lg font-semibold text-white mb-4">Available Cards</h3>
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-white/5 rounded-lg p-4 text-center">
                    <p className="text-3xl font-bold text-primary-400">{cards.length}</p>
                    <p className="text-white/60 text-sm">Total Cards</p>
                  </div>
                  <div className="bg-white/5 rounded-lg p-4 text-center">
                    <p className="text-3xl font-bold text-purple-400">
                      {new Set(cards.map((c) => c.bank)).size}
                    </p>
                    <p className="text-white/60 text-sm">Banks</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Right Column - Results */}
            <div className="xl:col-span-2 space-y-6">
              {!singleRecommendation && !comboRecommendation && !loading && (
                <div className="glass-card p-12 text-center">
                  <div className="inline-flex items-center justify-center w-20 h-20 rounded-full bg-white/5 mb-6">
                    <svg className="w-10 h-10 text-white/40" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                    </svg>
                  </div>
                  <h3 className="text-xl font-semibold text-white mb-2">Enter Your Spending</h3>
                  <p className="text-white/60">Fill in the form to get personalized card recommendations</p>
                </div>
              )}

              {loading && (
                <div className="glass-card p-12 text-center">
                  <div className="inline-flex items-center justify-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-400"></div>
                  </div>
                  <p className="text-white mt-4">Analyzing your spending pattern...</p>
                </div>
              )}

              {singleRecommendation && (
                <RecommendationResult recommendation={singleRecommendation} />
              )}

              {comboRecommendation && (
                <ComboResult recommendation={comboRecommendation} />
              )}

              {/* Charts */}
              {singleRecommendation && (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div className="glass-card p-6">
                    <RewardChart data={getChartData()} title="Top 5 Cards Comparison" />
                  </div>
                  <div className="glass-card p-6">
                    <ComparisonChart
                      singleData={singleRecommendation.recommended_card}
                      comboData={comboRecommendation}
                    />
                  </div>
                </div>
              )}
            </div>
          </div>
        </main>
      </div>
    </div>
  );
};

export default Dashboard;
