import React from 'react';
import {
  PieChart,
  Pie,
  Cell,
  ResponsiveContainer,
  Legend,
  Tooltip,
} from 'recharts';

/**
 * Pie chart showing reward distribution across categories.
 */
const ComparisonChart = ({ singleData, comboData }) => {
  const colors = ['#3b82f6', '#8b5cf6', '#22c55e', '#f59e0b'];

  const singleTotal = singleData
    ? singleData.food_points + singleData.travel_points + singleData.shopping_points + singleData.other_points
    : 0;

  const comboTotal = comboData?.total_annual_points || 0;

  const comparisonData = [
    { name: 'Single Card', value: singleTotal, color: colors[0] },
    { name: 'Card Combo', value: comboTotal, color: colors[2] },
  ];

  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      const data = payload[0];
      return (
        <div className="glass-card p-4 text-sm">
          <p className="font-semibold text-white">{data.name}</p>
          <p className="text-2xl font-bold" style={{ color: data.color }}>
            {data.value.toLocaleString()} pts
          </p>
        </div>
      );
    }
    return null;
  };

  return (
    <div className="w-full h-full">
      <h3 className="text-lg font-semibold text-white mb-4">Single vs Combo Comparison</h3>
      <ResponsiveContainer width="100%" height={250}>
        <PieChart>
          <Pie
            data={comparisonData}
            cx="50%"
            cy="50%"
            innerRadius={60}
            outerRadius={100}
            paddingAngle={5}
            dataKey="value"
            label={({ name, value }) => `${name}: ${value.toLocaleString()}`}
            labelLine={{ stroke: 'rgba(255,255,255,0.3)' }}
          >
            {comparisonData.map((entry, index) => (
              <Cell key={`cell-${index}`} fill={entry.color} />
            ))}
          </Pie>
          <Tooltip content={<CustomTooltip />} />
          <Legend
            wrapperStyle={{
              paddingTop: '20px',
            }}
          />
        </PieChart>
      </ResponsiveContainer>

      {/* Savings highlight */}
      {comboTotal > singleTotal && (
        <div className="mt-4 p-4 rounded-lg bg-accent-500/20 border border-accent-500/30">
          <p className="text-accent-300 text-sm text-center">
            <span className="font-bold">+{comboTotal - singleTotal}</span> extra points with combo!
          </p>
        </div>
      )}
    </div>
  );
};

export default ComparisonChart;
