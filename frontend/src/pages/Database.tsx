import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { databaseAPI } from '@/lib/api'
import { Database as DatabaseIcon, Download, Loader2 } from 'lucide-react'

const Database = () => {
  const queryClient = useQueryClient()
  
  const { data: databases, isLoading } = useQuery({
    queryKey: ['databases'],
    queryFn: databaseAPI.list,
  })
  
  const createDemoMutation = useMutation({
    mutationFn: databaseAPI.createDemo,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['databases'] })
    },
  })
  
  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-3xl font-bold text-white mb-2">Database Manager</h2>
          <p className="text-slate-400">Manage polymer reference libraries</p>
        </div>
        
        <button
          onClick={() => createDemoMutation.mutate()}
          disabled={createDemoMutation.isPending}
          className="btn btn-primary flex items-center space-x-2"
        >
          {createDemoMutation.isPending ? (
            <>
              <Loader2 className="w-5 h-5 animate-spin" />
              <span>Creating...</span>
            </>
          ) : (
            <>
              <Download className="w-5 h-5" />
              <span>Create Demo Database</span>
            </>
          )}
        </button>
      </div>
      
      {/* Statistics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card">
          <p className="text-slate-400 text-sm">Total Databases</p>
          <p className="text-3xl font-bold text-white mt-2">{databases?.count || 0}</p>
        </div>
        <div className="card">
          <p className="text-slate-400 text-sm">Total Spectra</p>
          <p className="text-3xl font-bold text-white mt-2">
            {databases?.databases.reduce((acc, db) => acc + (db.spectra_count || 0), 0) || 0}
          </p>
        </div>
        <div className="card">
          <p className="text-slate-400 text-sm">Total Size</p>
          <p className="text-3xl font-bold text-white mt-2">
            {((databases?.databases.reduce((acc, db) => acc + db.size, 0) || 0) / 1024 / 1024).toFixed(2)} MB
          </p>
        </div>
      </div>
      
      {/* Database List */}
      <div className="card">
        <h3 className="text-xl font-bold text-white mb-4">Available Databases</h3>
        
        {isLoading ? (
          <div className="flex items-center justify-center py-12">
            <Loader2 className="w-8 h-8 text-primary-500 animate-spin" />
          </div>
        ) : (
          <div className="space-y-4">
            {databases?.databases.map((db) => (
              <div key={db.name} className="bg-slate-700 rounded-lg p-6 hover:bg-slate-600 transition-colors">
                <div className="flex items-start justify-between">
                  <div className="flex items-start space-x-4">
                    <div className="p-3 bg-primary-600 rounded-lg">
                      <DatabaseIcon className="w-6 h-6 text-white" />
                    </div>
                    <div>
                      <h4 className="text-lg font-bold text-white mb-1">{db.name}</h4>
                      <p className="text-sm text-slate-400 mb-3">{db.filename}</p>
                      
                      <div className="flex items-center space-x-6 text-sm">
                        <div>
                          <span className="text-slate-400">Spectra: </span>
                          <span className="text-white font-medium">{db.spectra_count}</span>
                        </div>
                        <div>
                          <span className="text-slate-400">Size: </span>
                          <span className="text-white font-medium">
                            {(db.size / 1024 / 1024).toFixed(2)} MB
                          </span>
                        </div>
                        <div>
                          <span className="text-slate-400">Path: </span>
                          <span className="text-white font-mono text-xs">{db.path}</span>
                        </div>
                      </div>
                    </div>
                  </div>
                  
                  <button className="btn btn-secondary text-sm">
                    View Details
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
      
      {/* Database Information */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4">Supported Formats</h3>
          <div className="space-y-2">
            <div className="flex items-center justify-between p-3 bg-slate-700 rounded">
              <span className="text-white">CSV Files</span>
              <span className="text-green-400">✓ Supported</span>
            </div>
            <div className="flex items-center justify-between p-3 bg-slate-700 rounded">
              <span className="text-white">JCAMP-DX</span>
              <span className="text-green-400">✓ Supported</span>
            </div>
            <div className="flex items-center justify-between p-3 bg-slate-700 rounded">
              <span className="text-white">JSON Database</span>
              <span className="text-green-400">✓ Supported</span>
            </div>
          </div>
        </div>
        
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4">Database Sources</h3>
          <div className="space-y-3">
            <div className="p-3 bg-slate-700 rounded">
              <p className="text-white font-medium">Comprehensive Polymer Library</p>
              <p className="text-sm text-slate-400">117 spectra covering 12 polymers</p>
            </div>
            <div className="p-3 bg-slate-700 rounded">
              <p className="text-white font-medium">FTIR-Plastics Database</p>
              <p className="text-sm text-slate-400">6,000+ spectra from Zenodo</p>
            </div>
            <div className="p-3 bg-slate-700 rounded">
              <p className="text-white font-medium">OpenSpecy Community</p>
              <p className="text-sm text-slate-400">Community-contributed library</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Database
