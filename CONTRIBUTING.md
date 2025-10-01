# Contributing to Video Search & Download Application

Thank you for your interest in contributing to this project! 🎉

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)
- Error messages from console
- Your environment (OS, Python version, etc.)

### Suggesting Features

Feature requests are welcome! Please open an issue with:
- Clear description of the feature
- Use case/motivation
- Example implementation (if you have ideas)
- Any alternative solutions you've considered

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/VideoSearch.git
   cd VideoSearch
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update README.md if needed
   - Test your changes thoroughly

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: brief description of changes"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request**
   - Provide a clear description
   - Reference any related issues
   - Include screenshots for UI changes

## Code Style

### Python
- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings for classes and functions
- Keep functions focused and concise

### Example
```python
def search_videos(self, keyword):
    """
    Search for videos using the given keyword.
    
    Args:
        keyword (str): Search keyword
        
    Returns:
        list: List of video data dictionaries
    """
    # Implementation
    pass
```

### UI/UX
- Maintain consistent styling
- Use existing color scheme
- Test in both English and Chinese
- Ensure responsive layout

## Testing

Before submitting a PR:
- [ ] Test in both English and Chinese
- [ ] Test with both Pexels and Pixabay
- [ ] Test search functionality
- [ ] Test download functionality
- [ ] Test video preview
- [ ] Check for console errors
- [ ] Verify no new warnings

## Translation

If adding new UI elements:
- Add translations to both `en` and `zh-TW` in `TRANSLATIONS` dictionary
- Use `self.tr('key')` for all user-facing text
- Test language switching

## Areas for Contribution

- 🐛 Bug fixes
- ✨ New features
- 🌐 Additional language support
- 📚 Documentation improvements
- 🎨 UI/UX enhancements
- ⚡ Performance optimizations
- 🧪 Test coverage
- 🔧 Code refactoring

## Questions?

Feel free to open an issue for any questions about contributing!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

