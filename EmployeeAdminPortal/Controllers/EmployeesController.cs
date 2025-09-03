using EmployeeAdminPortal.Data;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.JsonPatch;
using EmployeeAdminPortal.Models.Entities;

namespace EmployeeAdminPortal.Controllers
{
    //localhost:xxxx/api/employees
    [Route("api/[controller]")]
    [ApiController]
    public class EmployeesController : ControllerBase
    {
        private readonly ApplicationDbContext dbContext;

        // Constructor to inject the ApplicationDbContext
        public EmployeesController(ApplicationDbContext dbContext) 
        { 
            this.dbContext = dbContext;

        }


        [HttpGet]
        public IActionResult GetAllEmployees()
        {
           var allEmployees = dbContext.Employees.ToList();
            return Ok(allEmployees);
        }

        // GET: api/employees/{id}
        [HttpGet("{id:guid}")]
        public IActionResult GetEmployeeById(Guid id)
        {
            var employee = dbContext.Employees.Find(id);
            if (employee == null)
            {
                return NotFound();
            }
            return Ok(employee);
        }

        // POST: api/employees
        [HttpPost]
        public IActionResult AddEmployee([FromBody] Employee employee)
        {
            if (employee == null)
            {
                return BadRequest("Employee payload is required.");
            }

            if (!TryValidateModel(employee))
            {
                return ValidationProblem(ModelState);
            }

            var emailExists = !string.IsNullOrWhiteSpace(employee.Email) && dbContext.Employees.Any(e => e.Email == employee.Email);
            if (emailExists)
            {
                ModelState.AddModelError("Email", "An employee with this email already exists.");
                return ValidationProblem(ModelState);
            }

            var newEmployee = new Employee
            {
                Id = Guid.NewGuid(),
                Name = employee.Name,
                Email = employee.Email,
                Phone = employee.Phone,
                Salary = employee.Salary
            };

            dbContext.Employees.Add(newEmployee);
            dbContext.SaveChanges();

            return CreatedAtAction(nameof(GetEmployeeById), new { id = newEmployee.Id }, newEmployee);
        }

        // PUT: api/employees/{id}
        [HttpPut("{id:guid}")]
        public IActionResult UpdateEmployee(Guid id, [FromBody] Employee employee)
        {
            if (employee == null)
            {
                return BadRequest("Employee payload is required.");
            }

            var existingEmployee = dbContext.Employees.Find(id);
            if (existingEmployee == null)
            {
                return NotFound();
            }

            existingEmployee.Name = employee.Name;
            existingEmployee.Email = employee.Email;
            existingEmployee.Phone = employee.Phone;
            existingEmployee.Salary = employee.Salary;

            if (!TryValidateModel(existingEmployee))
            {
                return ValidationProblem(ModelState);
            }

            var emailExists = !string.IsNullOrWhiteSpace(existingEmployee.Email) && dbContext.Employees.Any(e => e.Email == existingEmployee.Email && e.Id != id);
            if (emailExists)
            {
                ModelState.AddModelError("Email", "An employee with this email already exists.");
                return ValidationProblem(ModelState);
            }

            dbContext.SaveChanges();

            return Ok(existingEmployee);
        }

        // DELETE: api/employees/{id}
        [HttpDelete("{id:guid}")]
        public IActionResult DeleteEmployee(Guid id)
        {
            var employee = dbContext.Employees.Find(id);
            if (employee == null)
            {
                return NotFound();
            }

            dbContext.Employees.Remove(employee);
            dbContext.SaveChanges();

            return NoContent();
        }

        // PATCH: api/employees/{id}
        [HttpPatch("{id:guid}")]
        public IActionResult PatchEmployee(Guid id, [FromBody] JsonPatchDocument<Employee> patchDoc)
        {
            if (patchDoc == null)
            {
                return BadRequest("Patch document is required.");
            }

            var employee = dbContext.Employees.Find(id);
            if (employee == null)
            {
                return NotFound();
            }

            patchDoc.ApplyTo(employee, ModelState);
            if (!ModelState.IsValid)
            {
                return ValidationProblem(ModelState);
            }

            if (!TryValidateModel(employee))
            {
                return ValidationProblem(ModelState);
            }

            // If email changed via patch, enforce uniqueness
            if (!string.IsNullOrWhiteSpace(employee.Email))
            {
                var emailExists = dbContext.Employees.Any(e => e.Email == employee.Email && e.Id != id);
                if (emailExists)
                {
                    ModelState.AddModelError("Email", "An employee with this email already exists.");
                    return ValidationProblem(ModelState);
                }
            }

            dbContext.SaveChanges();
            return Ok(employee);
        }
    }
}
