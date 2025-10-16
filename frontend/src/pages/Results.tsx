import { FileText, Download, Share2 } from 'lucide-react'

const Results = () => {
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-3xl font-bold text-white mb-2">Analysis Results</h2>
        <p className="text-slate-400">View and export analysis reports</p>
      </div>
      
      <div className="card">
        <div className="text-center py-12">
          <FileText className="w-16 h-16 mx-auto text-slate-600 mb-4" />
          <h3 className="text-xl font-bold text-white mb-2">No Results Yet</h3>
          <p className="text-slate-400 mb-6">
            Results storage functionality coming soon!<br />
            For now, results are displayed on the Analysis page
          </p>
          <div className="flex items-center justify-center space-x-4">
            <button className="btn btn-primary flex items-center space-x-2">
              <Download className="w-5 h-5" />
              <span>Export Results</span>
            </button>
            <button className="btn btn-secondary flex items-center space-x-2">
              <Share2 className="w-5 h-5" />
              <span>Share Report</span>
            </button>
          </div>
        </div>
      </div>
      
      {/* Placeholder for future features */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4">Recent Analyses</h3>
          <p className="text-slate-400 text-sm">Analysis history will appear here</p>
        </div>
        
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4">Export Options</h3>
          <div className="space-y-2">
            <div className="p-3 bg-slate-700 rounded flex items-center justify-between">
              <span className="text-white">PDF Report</span>
              <span className="text-slate-400 text-sm">Coming soon</span>
            </div>
            <div className="p-3 bg-slate-700 rounded flex items-center justify-between">
              <span className="text-white">CSV Export</span>
              <span className="text-green-400 text-sm">Available</span>
            </div>
            <div className="p-3 bg-slate-700 rounded flex items-center justify-between">
              <span className="text-white">JSON Data</span>
              <span className="text-green-400 text-sm">Available</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Results
