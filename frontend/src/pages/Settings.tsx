import { Settings as SettingsIcon, Save, RotateCcw } from 'lucide-react'

const Settings = () => {
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-3xl font-bold text-white mb-2">Settings</h2>
        <p className="text-slate-400">Configure application preferences</p>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Processing Settings */}
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4 flex items-center space-x-2">
            <SettingsIcon className="w-5 h-5" />
            <span>Default Processing</span>
          </h3>
          
          <div className="space-y-4">
            <div>
              <label className="block text-sm text-slate-400 mb-2">Default Wavenumber Range</label>
              <div className="grid grid-cols-2 gap-3">
                <input type="number" className="input" placeholder="Min (400)" defaultValue={400} />
                <input type="number" className="input" placeholder="Max (4000)" defaultValue={4000} />
              </div>
            </div>
            
            <div>
              <label className="block text-sm text-slate-400 mb-2">Resolution (cm⁻¹)</label>
              <input type="number" className="input" defaultValue={4} />
            </div>
            
            <div>
              <label className="block text-sm text-slate-400 mb-2">Default Normalization</label>
              <select className="input">
                <option value="minmax">Min-Max</option>
                <option value="vector">Vector</option>
                <option value="area">Area</option>
                <option value="peak">Peak</option>
              </select>
            </div>
            
            <div className="space-y-2">
              <label className="flex items-center space-x-2">
                <input type="checkbox" className="w-4 h-4" defaultChecked />
                <span className="text-white">Enable baseline correction by default</span>
              </label>
              <label className="flex items-center space-x-2">
                <input type="checkbox" className="w-4 h-4" defaultChecked />
                <span className="text-white">Enable smoothing by default</span>
              </label>
            </div>
          </div>
        </div>
        
        {/* Analysis Settings */}
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4">Analysis Options</h3>
          
          <div className="space-y-4">
            <div>
              <label className="block text-sm text-slate-400 mb-2">Default Matching Algorithm</label>
              <select className="input">
                <option value="pearson">Pearson Correlation</option>
                <option value="cosine">Cosine Similarity</option>
                <option value="euclidean">Euclidean Distance</option>
                <option value="sam">Spectral Angle Mapper</option>
              </select>
            </div>
            
            <div>
              <label className="block text-sm text-slate-400 mb-2">Top Matches to Display</label>
              <input type="number" className="input" defaultValue={5} min={1} max={20} />
            </div>
            
            <div>
              <label className="block text-sm text-slate-400 mb-2">Minimum Confidence Threshold</label>
              <select className="input">
                <option value="0">All Results</option>
                <option value="60">Fair (60%+)</option>
                <option value="75">Good (75%+)</option>
                <option value="85">Very Good (85%+)</option>
                <option value="95">Excellent (95%+)</option>
              </select>
            </div>
          </div>
        </div>
        
        {/* Display Settings */}
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4">Display Preferences</h3>
          
          <div className="space-y-4">
            <div>
              <label className="block text-sm text-slate-400 mb-2">Theme</label>
              <select className="input">
                <option value="dark">Dark (Current)</option>
                <option value="light">Light</option>
                <option value="auto">Auto (System)</option>
              </select>
            </div>
            
            <div>
              <label className="block text-sm text-slate-400 mb-2">Chart Color Scheme</label>
              <select className="input">
                <option value="blue">Blue</option>
                <option value="green">Green</option>
                <option value="purple">Purple</option>
              </select>
            </div>
            
            <div className="space-y-2">
              <label className="flex items-center space-x-2">
                <input type="checkbox" className="w-4 h-4" defaultChecked />
                <span className="text-white">Show grid lines on charts</span>
              </label>
              <label className="flex items-center space-x-2">
                <input type="checkbox" className="w-4 h-4" defaultChecked />
                <span className="text-white">Animate transitions</span>
              </label>
            </div>
          </div>
        </div>
        
        {/* System Info */}
        <div className="card">
          <h3 className="text-lg font-bold text-white mb-4">System Information</h3>
          
          <div className="space-y-3">
            <div className="flex items-center justify-between p-3 bg-slate-700 rounded">
              <span className="text-slate-400">Version</span>
              <span className="text-white font-mono">v2.0.0</span>
            </div>
            <div className="flex items-center justify-between p-3 bg-slate-700 rounded">
              <span className="text-slate-400">API Endpoint</span>
              <span className="text-white font-mono text-sm">http://localhost:8000</span>
            </div>
            <div className="flex items-center justify-between p-3 bg-slate-700 rounded">
              <span className="text-slate-400">Build</span>
              <span className="text-white font-mono">Production</span>
            </div>
          </div>
        </div>
      </div>
      
      {/* Action Buttons */}
      <div className="flex items-center space-x-4">
        <button className="btn btn-primary flex items-center space-x-2">
          <Save className="w-5 h-5" />
          <span>Save Settings</span>
        </button>
        <button className="btn btn-secondary flex items-center space-x-2">
          <RotateCcw className="w-5 h-5" />
          <span>Reset to Defaults</span>
        </button>
      </div>
    </div>
  )
}

export default Settings
