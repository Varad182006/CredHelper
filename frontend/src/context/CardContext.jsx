import React, { createContext, useContext, useState, useEffect } from 'react';
import { cardsAPI, recommendationsAPI } from '../utils/api';

const CardContext = createContext(null);

export const useCards = () => {
  const context = useContext(CardContext);
  if (!context) {
    throw new Error('useCards must be used within a CardProvider');
  }
  return context;
};

export const CardProvider = ({ children }) => {
  const [cards, setCards] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Fetch all cards on mount
  useEffect(() => {
    fetchCards();
  }, []);

  const fetchCards = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await cardsAPI.getAll();
      setCards(response.data);
    } catch (err) {
      setError('Failed to fetch cards');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const getRecommendation = async (spending) => {
    try {
      const response = await recommendationsAPI.getSingle(spending);
      return { success: true, data: response.data };
    } catch (err) {
      return {
        success: false,
        error: err.response?.data?.detail || 'Failed to get recommendation',
      };
    }
  };

  const getComboRecommendation = async (spending) => {
    try {
      const response = await recommendationsAPI.getCombo(spending);
      return { success: true, data: response.data };
    } catch (err) {
      return {
        success: false,
        error: err.response?.data?.detail || 'Failed to get combo recommendation',
      };
    }
  };

  const filterCards = (filters) => {
    let filtered = cards;

    if (filters.bank) {
      filtered = filtered.filter((c) =>
        c.bank.toLowerCase().includes(filters.bank.toLowerCase())
      );
    }

    if (filters.maxFee !== null && filters.maxFee !== undefined) {
      filtered = filtered.filter((c) => c.annual_fee <= filters.maxFee);
    }

    if (filters.minRewardRate !== null && filters.minRewardRate !== undefined) {
      filtered = filtered.filter(
        (c) => (c.food_reward_rate + c.travel_reward_rate + c.shopping_reward_rate) / 3 >= filters.minRewardRate
      );
    }

    return filtered;
  };

  const value = {
    cards,
    loading,
    error,
    fetchCards,
    getRecommendation,
    getComboRecommendation,
    filterCards,
  };

  return <CardContext.Provider value={value}>{children}</CardContext.Provider>;
};
