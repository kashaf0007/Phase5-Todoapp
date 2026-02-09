import React from 'react';
import TaskList from './TaskList';

const SearchResultsPage = ({ searchResults, onTaskClick }) => {
  return (
    <div className="search-results-page">
      <h2>Search Results ({searchResults.length} tasks found)</h2>
      
      {searchResults.length > 0 ? (
        <TaskList 
          tasks={searchResults} 
          onTaskClick={onTaskClick}
          showMetadata={true}
        />
      ) : (
        <p>No tasks found matching your search criteria.</p>
      )}
    </div>
  );
};

export default SearchResultsPage;