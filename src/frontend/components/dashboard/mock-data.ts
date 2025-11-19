import { DashboardStats } from './DashboardView';

const words = [
    { word: 'atendimento', count: 38 },
    { word: 'conta', count: 31 },
    { word: 'gás', count: 28 },
    { word: 'vazamento', count: 14 },
    { word: 'instalação', count: 18 },
    { word: 'suporte', count: 22 },
    { word: 'ligação', count: 25 },
    { word: 'troca', count: 10 },
    { word: 'fatura', count: 19 },
    { word: 'pagamento', count: 17 },
    { word: 'prazo', count: 12 },
    { word: 'agendamento', count: 16 },
    { word: 'técnico', count: 13 },
    { word: 'urgente', count: 9 },
];

const days = Array.from({ length: 14 }).map((_, i) => {
    const date = new Date();
    date.setDate(date.getDate() - (13 - i));
    return date.toISOString().slice(0, 10);
});

const mock: DashboardStats = {
    totalCalls: 1243,
    averageScore: 76.4,
    averageDurationSec: 5 * 60 + 32,
    mostRepeatedWords: words.sort((a, b) => b.count - a.count).slice(0, 20),
    sentimentOverTime: days.map((d, i) => ({ date: d, score: 60 + Math.round(30 * Math.abs(Math.sin(i / 3))) })),
    callsPerDay: days.map((d, i) => ({ date: d, count: 40 + Math.round(25 * Math.abs(Math.cos(i / 2))) })),
};

export default mock; 