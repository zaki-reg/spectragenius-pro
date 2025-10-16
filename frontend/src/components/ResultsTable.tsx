import { MatchResult } from '@/lib/api'

interface ResultsTableProps {
  matches: MatchResult[]
}

const ResultsTable = ({ matches }: ResultsTableProps) => {
  const getConfidenceBadge = (confidence: string) => {
    const colors = {
      'Excellent': 'bg-green-500/10 text-green-400 border-green-500/20',
      'Very Good': 'bg-blue-500/10 text-blue-400 border-blue-500/20',
      'Good': 'bg-cyan-500/10 text-cyan-400 border-cyan-500/20',
      'Fair': 'bg-yellow-500/10 text-yellow-400 border-yellow-500/20',
      'Poor': 'bg-red-500/10 text-red-400 border-red-500/20',
    }
    
    return colors[confidence as keyof typeof colors] || colors['Poor']
  }
  
  return (
    <div className="overflow-x-auto">
      <table className="w-full">
        <thead>
          <tr className="border-b border-slate-700">
            <th className="text-left py-3 px-4 text-slate-400 font-medium">Rank</th>
            <th className="text-left py-3 px-4 text-slate-400 font-medium">Polymer</th>
            <th className="text-left py-3 px-4 text-slate-400 font-medium">Match Score</th>
            <th className="text-left py-3 px-4 text-slate-400 font-medium">Confidence</th>
            <th className="text-left py-3 px-4 text-slate-400 font-medium">Library ID</th>
          </tr>
        </thead>
        <tbody>
          {matches.map((match) => (
            <tr key={match.rank} className="border-b border-slate-700 hover:bg-slate-700/50">
              <td className="py-3 px-4">
                <span className="text-white font-bold text-lg">{match.rank}</span>
              </td>
              <td className="py-3 px-4">
                <span className="text-white font-medium">{match.polymer}</span>
              </td>
              <td className="py-3 px-4">
                <div className="flex items-center space-x-2">
                  <div className="flex-1 bg-slate-700 rounded-full h-2 overflow-hidden">
                    <div
                      className="bg-primary-500 h-full"
                      style={{ width: `${match.match_score}%` }}
                    />
                  </div>
                  <span className="text-white font-mono text-sm">{match.match_score.toFixed(2)}%</span>
                </div>
              </td>
              <td className="py-3 px-4">
                <span className={`px-3 py-1 rounded-full text-sm border ${getConfidenceBadge(match.confidence)}`}>
                  {match.confidence}
                </span>
              </td>
              <td className="py-3 px-4">
                <span className="text-slate-400 font-mono text-sm">{match.library_id}</span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default ResultsTable
