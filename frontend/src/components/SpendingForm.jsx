import React from 'react';

/**
 * Form for entering monthly spending by category.
 */
const SpendingForm = ({ onSubmit, loading }) => {
  const [formData, setFormData] = React.useState({
    monthly_food: '',
    monthly_travel: '',
    monthly_shopping: '',
    monthly_other: '',
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({
      monthly_food: parseFloat(formData.monthly_food) || 0,
      monthly_travel: parseFloat(formData.monthly_travel) || 0,
      monthly_shopping: parseFloat(formData.monthly_shopping) || 0,
      monthly_other: parseFloat(formData.monthly_other) || 0,
    });
  };

  const inputFields = [
    { name: 'monthly_food', label: 'Food & Dining', icon: '🍽️', placeholder: '₹ 5,000' },
    { name: 'monthly_travel', label: 'Travel', icon: '✈️', placeholder: '₹ 3,000' },
    { name: 'monthly_shopping', label: 'Shopping', icon: '🛒', placeholder: '₹ 10,000' },
    { name: 'monthly_other', label: 'Other', icon: '📦', placeholder: '₹ 2,000' },
  ];

  return (
    <form onSubmit={handleSubmit} className="glass-card p-6">
      <h3 className="text-lg font-semibold text-white mb-2">Enter Your Monthly Spending</h3>
      <p className="text-white/60 text-sm mb-6">We'll analyze your spending to find the best cards</p>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
        {inputFields.map((field) => (
          <div key={field.name}>
            <label className="block text-sm font-medium text-white/80 mb-2">
              <span className="mr-2">{field.icon}</span>
              {field.label}
            </label>
            <div className="relative">
              <span className="absolute left-4 top-1/2 -translate-y-1/2 text-white/40">₹</span>
              <input
                type="number"
                name={field.name}
                value={formData[field.name]}
                onChange={handleChange}
                className="glass-input w-full pl-8 pr-4 py-3"
                placeholder={field.placeholder}
                min="0"
                step="100"
              />
            </div>
          </div>
        ))}
      </div>

      <button
        type="submit"
        disabled={loading}
        className="glass-button w-full flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {loading ? (
          <>
            <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
            </svg>
            Analyzing...
          </>
        ) : (
          <>
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
            </svg>
            Get Recommendations
          </>
        )}
      </button>
    </form>
  );
};

export default SpendingForm;
